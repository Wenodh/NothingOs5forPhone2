#!/usr/bin/env python3
"""Inspect vendor Git LFS pointers and query object availability without downloading payloads."""
from __future__ import annotations

import base64
import fnmatch
import json
import re
import sys
from urllib.error import HTTPError, URLError
from urllib.parse import quote
from urllib.request import Request, urlopen

OWNER_REPO = "Szmazwidi/android_vendor_nothing_Pong"
VENDOR_COMMIT = "98f9d0c45cc65c85700b5c4d060d40f212777ade"
API_ROOT = f"https://api.github.com/repos/{OWNER_REPO}"
USER_AGENT = "NothingOs5forPhone2-source-audit/1.0"
MAX_RESPONSE = 12 * 1024 * 1024
POINTER_VERSION = "version https://git-lfs.github.com/spec/v1"
OID_RE = re.compile(r"^oid sha256:([0-9a-f]{64})$")
SIZE_RE = re.compile(r"^size ([0-9]+)$")


class AuditError(RuntimeError):
    pass


def request_bytes(url: str, *, data: bytes | None = None,
                  headers: dict[str, str] | None = None) -> bytes:
    request_headers = {"User-Agent": USER_AGENT}
    request_headers.update(headers or {})
    request = Request(url, data=data, headers=request_headers)
    try:
        with urlopen(request, timeout=30) as response:
            if response.status != 200:
                raise AuditError(f"HTTP {response.status} from {url}")
            payload = response.read(MAX_RESPONSE + 1)
    except (HTTPError, URLError, TimeoutError) as exc:
        raise AuditError(f"Request failed for {url}: {exc}") from exc
    if len(payload) > MAX_RESPONSE:
        raise AuditError(f"Response exceeds {MAX_RESPONSE} bytes: {url}")
    return payload


def api_json(url: str) -> dict:
    raw = request_bytes(
        url,
        headers={"Accept": "application/vnd.github+json", "X-GitHub-Api-Version": "2022-11-28"},
    )
    try:
        value = json.loads(raw.decode("utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise AuditError(f"Invalid JSON from GitHub API: {url}") from exc
    if not isinstance(value, dict):
        raise AuditError(f"Unexpected GitHub API response: {url}")
    return value


def main() -> int:
    try:
        tree = api_json(f"{API_ROOT}/git/trees/{VENDOR_COMMIT}?recursive=1")
        if tree.get("sha") != VENDOR_COMMIT:
            raise AuditError("Vendor tree response did not match the pinned commit")
        if tree.get("truncated"):
            raise AuditError("Vendor Git tree response was truncated; refusing partial LFS audit")
        entries = {
            item.get("path"): item
            for item in tree.get("tree", [])
            if isinstance(item, dict) and item.get("type") == "blob"
        }

        attr_entry = entries.get(".gitattributes")
        if not attr_entry:
            raise AuditError("Pinned vendor tree has no .gitattributes")
        attr_blob = api_json(f"{API_ROOT}/git/blobs/{attr_entry['sha']}")
        if attr_blob.get("encoding") != "base64":
            raise AuditError(".gitattributes blob was not returned as base64")
        attributes = base64.b64decode(attr_blob.get("content", "")).decode("utf-8")
        patterns = []
        for line in attributes.splitlines():
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            fields = line.split()
            if len(fields) >= 2 and "filter=lfs" in fields[1:]:
                patterns.append(fields[0])

        if not patterns:
            print("PASS no Git LFS patterns are declared in the pinned vendor .gitattributes")
            return 0

        lfs_paths = sorted(
            path for path in entries
            if any(fnmatch.fnmatchcase(path, pattern) for pattern in patterns)
        )
        if len(lfs_paths) != len(patterns):
            missing = sorted(set(patterns) - set(lfs_paths))
            raise AuditError(f"Git LFS attribute patterns did not resolve to tracked files: {missing}")

        objects = []
        for path in lfs_paths:
            entry = entries[path]
            blob = api_json(f"{API_ROOT}/git/blobs/{entry['sha']}")
            if blob.get("encoding") != "base64":
                raise AuditError(f"LFS pointer blob is not base64: {path}")
            pointer = base64.b64decode(blob.get("content", "")).decode("utf-8").strip().splitlines()
            if len(pointer) != 3 or pointer[0] != POINTER_VERSION:
                raise AuditError(f"Invalid Git LFS pointer format: {path}")
            oid_match, size_match = OID_RE.fullmatch(pointer[1]), SIZE_RE.fullmatch(pointer[2])
            if not oid_match or not size_match:
                raise AuditError(f"Invalid Git LFS oid/size fields: {path}")
            oid, size = oid_match.group(1), int(size_match.group(1))
            objects.append({"oid": oid, "size": size, "path": path})
            print(f"PASS pointer {path}: sha256:{oid} ({size} bytes)")

        batch_url = f"https://github.com/{OWNER_REPO}.git/info/lfs/objects/batch"
        batch_body = json.dumps({
            "operation": "download",
            "transfers": ["basic"],
            "ref": {"name": "refs/heads/lineage-24.0"},
            "objects": [{"oid": item["oid"], "size": item["size"]} for item in objects],
        }).encode("utf-8")
        batch_raw = request_bytes(
            batch_url,
            data=batch_body,
            headers={
                "Accept": "application/vnd.git-lfs+json",
                "Content-Type": "application/vnd.git-lfs+json",
            },
        )
        try:
            batch = json.loads(batch_raw.decode("utf-8"))
        except (UnicodeDecodeError, json.JSONDecodeError) as exc:
            raise AuditError("Git LFS batch endpoint returned invalid JSON") from exc
        returned = batch.get("objects", []) if isinstance(batch, dict) else []
        by_oid = {item.get("oid"): item for item in returned if isinstance(item, dict)}
        for item in objects:
            response = by_oid.get(item["oid"])
            if not response:
                raise AuditError(f"Git LFS batch response omitted object {item['oid']}")
            if response.get("error"):
                error = response["error"]
                raise AuditError(
                    f"Git LFS object unavailable for {item['path']}: "
                    f"HTTP {error.get('code')} {error.get('message', '')}"
                )
            action = response.get("actions", {}).get("download", {})
            if not action.get("href"):
                raise AuditError(f"No download action returned for {item['path']}")
        total = sum(item["size"] for item in objects)
        print(f"PASS Git LFS pointers: {len(objects)} valid pointer files")
        print(f"PASS Git LFS batch: download actions available for all {len(objects)} objects")
        print(f"INFO payload bytes not downloaded: {total}")
        print("LIMITATION: a batch download action is an availability signal, not a payload checksum verification.")
    except (AuditError, OSError, KeyError, TypeError, ValueError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
