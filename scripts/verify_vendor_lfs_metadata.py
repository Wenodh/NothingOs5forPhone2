#!/usr/bin/env python3
"""Check pinned vendor LFS pointer metadata and availability without downloading payloads."""
from __future__ import annotations

import fnmatch
import json
import re
import sys
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

OWNER_REPO = "Szmazwidi/android_vendor_nothing_Pong"
VENDOR_COMMIT = "98f9d0c45cc65c85700b5c4d060d40f212777ade"
RAW_ATTRIBUTES_URL = (
    "https://raw.githubusercontent.com/"
    f"{OWNER_REPO}/{VENDOR_COMMIT}/.gitattributes"
)
LFS_BATCH_URL = f"https://github.com/{OWNER_REPO}.git/info/lfs/objects/batch"
USER_AGENT = "NothingOs5forPhone2-source-audit/1.0"
POINTER_VERSION = "version https://git-lfs.github.com/spec/v1"
OID_RE = re.compile(r"^oid sha256:([0-9a-f]{64})$")
SIZE_RE = re.compile(r"^size ([0-9]+)$")

# These pointer records were read from Git blobs at VENDOR_COMMIT. CI checks
# their pinned metadata and asks the LFS batch endpoint for download actions;
# it deliberately never follows those actions.
OBJECTS = [
    {
        "path": "proprietary/vendor/lib64/libarcsoft_super_night_raw.so",
        "oid": "1cbc0fc182308bd32f2372737929e3a2de43d1b779a8f9b74663f3279e63ce77",
        "size": 62119440,
    },
    {
        "path": "proprietary/vendor/lib64/libarcsoft_t_hdr_raw.so",
        "oid": "6d936dc549089047337e19c169d542b748d15a99be0f9551af47c3e7e0d7a095",
        "size": 87802216,
    },
    {
        "path": "proprietary/vendor/lib64/libarcsoft_t_hdr_raw_front.so",
        "oid": "d949a0df4df699a782273962051c0f0fcfc82e27d4dd0ee3bf733f5fe0f9607e",
        "size": 71232248,
    },
    {
        "path": "proprietary/vendor/lib64/libarcsoft_turbo_fusion_raw_portrait_super_night.so",
        "oid": "b4ba81ed3966ef1ea8a048b258a5c11023c7e548506f7a175d1f2743231348f1",
        "size": 57703872,
    },
    {
        "path": "proprietary/vendor/lib64/libarcsoft_turbo_fusion_raw_super_night.so",
        "oid": "44a1e9ab4bc1b71230f00595456159562684f00af7411e505185776ce33954e4",
        "size": 69479704,
    },
    {
        "path": "proprietary/vendor/lib64/libmorpho_RawDeepDenoise.so",
        "oid": "6704ae47162005066c17488c5755642ec1c5409d73d288cb16c4e63038d496f0",
        "size": 88225464,
    },
]


class AuditError(RuntimeError):
    pass


def request_bytes(url: str, *, data: bytes | None = None,
                  headers: dict[str, str] | None = None,
                  limit: int = 2 * 1024 * 1024) -> bytes:
    request_headers = {"User-Agent": USER_AGENT}
    request_headers.update(headers or {})
    request = Request(url, data=data, headers=request_headers)
    try:
        with urlopen(request, timeout=30) as response:
            if response.status != 200:
                raise AuditError(f"HTTP {response.status} from {url}")
            payload = response.read(limit + 1)
    except (HTTPError, URLError, TimeoutError) as exc:
        raise AuditError(f"Request failed for {url}: {exc}") from exc
    if len(payload) > limit:
        raise AuditError(f"Response exceeds {limit} bytes: {url}")
    return payload


def main() -> int:
    try:
        attributes = request_bytes(RAW_ATTRIBUTES_URL).decode("utf-8")
        patterns = []
        for line in attributes.splitlines():
            fields = line.strip().split()
            if fields and "filter=lfs" in fields[1:]:
                patterns.append(fields[0])

        for item in OBJECTS:
            if not any(fnmatch.fnmatchcase(item["path"], pattern) for pattern in patterns):
                raise AuditError(f"Pinned LFS path is no longer declared in .gitattributes: {item['path']}")
            if len(item["oid"]) != 64 or item["size"] <= 0:
                raise AuditError(f"Invalid pinned LFS metadata: {item['path']}")
            print(f"PASS pointer metadata {item['path']}: sha256:{item['oid']} ({item['size']} bytes)")

        if len(patterns) != len(OBJECTS):
            raise AuditError(
                f"Expected {len(OBJECTS)} explicit LFS attributes, found {len(patterns)}"
            )

        body = json.dumps({
            "operation": "download",
            "transfers": ["basic"],
            "ref": {"name": "refs/heads/lineage-24.0"},
            "objects": [{"oid": item["oid"], "size": item["size"]} for item in OBJECTS],
        }).encode("utf-8")
        raw = request_bytes(
            LFS_BATCH_URL,
            data=body,
            headers={
                "Accept": "application/vnd.git-lfs+json",
                "Content-Type": "application/vnd.git-lfs+json",
            },
        )
        try:
            response = json.loads(raw.decode("utf-8"))
        except (UnicodeDecodeError, json.JSONDecodeError) as exc:
            raise AuditError("Git LFS batch endpoint returned invalid JSON") from exc
        returned = response.get("objects", []) if isinstance(response, dict) else []
        by_oid = {item.get("oid"): item for item in returned if isinstance(item, dict)}
        for item in OBJECTS:
            result = by_oid.get(item["oid"])
            if not result:
                raise AuditError(f"Git LFS batch response omitted {item['path']}")
            if result.get("error"):
                error = result["error"]
                raise AuditError(
                    f"Git LFS object unavailable for {item['path']}: "
                    f"HTTP {error.get('code')} {error.get('message', '')}"
                )
            if not result.get("actions", {}).get("download", {}).get("href"):
                raise AuditError(f"No LFS download action returned for {item['path']}")

        total = sum(item["size"] for item in OBJECTS)
        print(f"PASS Git LFS pointer metadata: {len(OBJECTS)} pinned objects")
        print(f"PASS Git LFS batch: download actions available for all {len(OBJECTS)} objects")
        print(f"INFO payload bytes not downloaded: {total}")
        print("LIMITATION: no LFS payload was fetched or hashed; availability is not redistribution permission.")
    except (AuditError, OSError, KeyError, TypeError, ValueError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
