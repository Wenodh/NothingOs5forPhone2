#!/usr/bin/env python3
"""Preflight all upstream patches against exact pinned base-file contents.

This is deliberately not a repo sync: it downloads only the 101 source files
listed in the patch index, verifies their before-SHA256 values, then runs
read-only git apply --check for each patch in an isolated temporary tree.
"""
from __future__ import annotations

import base64
import concurrent.futures
import hashlib
import json
import os
import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ET
from pathlib import Path, PurePosixPath
from urllib.error import HTTPError, URLError
from urllib.parse import quote, urlparse
from urllib.request import Request, urlopen

from validate_source_snapshot import (
    ValidationError,
    safe_relative_path,
    validate_patch_series_manifest,
)

UPSTREAM_COMMIT = "3e84d58862728242c8802d785df6c21eec414ed8"
RAW_ROOT = (
    "https://raw.githubusercontent.com/Szmazwidi/"
    f"android_device_nothing_Pong/{UPSTREAM_COMMIT}/manifests"
)
MAX_SOURCE_FILE_BYTES = 4 * 1024 * 1024
MAX_PATCH_BYTES = 8 * 1024 * 1024
MAX_TOTAL_SOURCE_BYTES = 32 * 1024 * 1024
MAX_WORKERS = 8


def fetch_bytes(url: str, limit: int) -> bytes:
    request = Request(url, headers={"User-Agent": "NothingOs5forPhone2-source-audit/1.0"})
    try:
        with urlopen(request, timeout=30) as response:
            if response.status != 200:
                raise ValidationError(f"HTTP {response.status} fetching {url}")
            final_host = urlparse(response.geturl()).hostname
            allowed = {"raw.githubusercontent.com", "android.googlesource.com"}
            if final_host not in allowed:
                raise ValidationError(f"Unexpected source host {final_host} for {url}")
            payload = response.read(limit + 1)
    except (HTTPError, URLError, TimeoutError) as exc:
        raise ValidationError(f"Unable to fetch {url}: {exc}") from exc
    if len(payload) > limit:
        raise ValidationError(f"Source file exceeds {limit} bytes: {url}")
    return payload


def manifest_projects(path: Path) -> tuple[dict[str, ET.Element], dict[str, str], str | None]:
    try:
        root = ET.parse(path).getroot()
    except (ET.ParseError, OSError) as exc:
        raise ValidationError(f"Cannot parse pinned manifest: {exc}") from exc
    if root.tag != "manifest":
        raise ValidationError("Pinned full manifest root is not <manifest>")
    remotes = {
        node.get("name"): node.get("fetch", "")
        for node in root.findall("remote")
        if node.get("name")
    }
    default = root.find("default")
    default_remote = default.get("remote") if default is not None else None
    projects = {}
    for project in root.findall("project"):
        name = project.get("name")
        checkout = project.get("path") or name
        if not name or not checkout or checkout in projects:
            raise ValidationError(f"Invalid or duplicate manifest project path: {checkout}")
        projects[checkout] = project
    return projects, remotes, default_remote


def source_url(project: ET.Element, remotes: dict[str, str],
               default_remote: str | None, revision: str, path: str) -> tuple[str, str]:
    name = project.get("name", "")
    remote_name = project.get("remote") or default_remote
    fetch = remotes.get(remote_name or "", "")
    parsed = urlparse(fetch)
    encoded_path = quote(path, safe="/")
    if parsed.hostname in ("github.com", "www.github.com"):
        owner_repo = "/".join(part for part in (parsed.path.strip("/"), name.strip("/")) if part)
        if len(owner_repo.split("/")) != 2:
            raise ValidationError(f"Unsupported GitHub project name: {name}")
        return (
            f"https://raw.githubusercontent.com/{owner_repo}/{revision}/{encoded_path}",
            "raw-github",
        )
    if parsed.hostname == "android.googlesource.com":
        repo_path = "/".join(part for part in (parsed.path.strip("/"), name.strip("/")) if part)
        return (
            f"https://android.googlesource.com/{repo_path}/+/{revision}/{encoded_path}?format=TEXT",
            "gitiles",
        )
    raise ValidationError(f"Unsupported source remote for patch target {name}: {fetch}")


def fetch_source_file(url_and_kind: tuple[str, str]) -> bytes:
    url, kind = url_and_kind
    payload = fetch_bytes(url, MAX_SOURCE_FILE_BYTES)
    if kind == "gitiles":
        try:
            return base64.b64decode(payload, validate=False)
        except ValueError as exc:
            raise ValidationError(f"Gitiles returned invalid base64 for {url}") from exc
    return payload


def run_patch_check(project_dir: Path, patch_path: Path,
                    file_entries: list[dict]) -> None:
    check = subprocess.run(
        ["git", "apply", "--check", "--verbose", str(patch_path)],
        cwd=project_dir,
        env={
            **os.environ,
            "GIT_TERMINAL_PROMPT": "0",
            "GIT_LFS_SKIP_SMUDGE": "1",
            "GIT_CONFIG_NOSYSTEM": "1",
        },
        capture_output=True,
        text=True,
        timeout=60,
        check=False,
    )
    if check.returncode:
        details = (check.stdout + "\n" + check.stderr).strip()
        raise ValidationError(
            f"git apply --check failed for {patch_path.name}: {details[-5000:]}"
        )

    # Apply only to the temporary file snapshot, never to a source checkout.
    apply = subprocess.run(
        ["git", "apply", "--verbose", str(patch_path)],
        cwd=project_dir,
        env={
            **os.environ,
            "GIT_TERMINAL_PROMPT": "0",
            "GIT_LFS_SKIP_SMUDGE": "1",
            "GIT_CONFIG_NOSYSTEM": "1",
        },
        capture_output=True,
        text=True,
        timeout=60,
        check=False,
    )
    if apply.returncode:
        details = (apply.stdout + "\n" + apply.stderr).strip()
        raise ValidationError(
            f"git apply failed in disposable snapshot for {patch_path.name}: {details[-5000:]}"
        )

    for entry in file_entries:
        relative = safe_relative_path(entry.get("path"), patch_path.name)
        target = project_dir.joinpath(*relative.parts)
        expected = entry.get("after")
        if expected is None:
            if target.exists():
                raise ValidationError(f"Expected deleted file still exists: {patch_path.name}/{relative}")
            continue
        if not target.is_file():
            raise ValidationError(f"Patched file is missing: {patch_path.name}/{relative}")
        actual = hashlib.sha256(target.read_bytes()).hexdigest()
        if actual != expected:
            raise ValidationError(
                f"Post-patch SHA-256 mismatch: {patch_path.name}/{relative}; "
                f"expected {expected}, got {actual}"
            )


def main() -> int:
    total_source_bytes = 0
    try:
        with tempfile.TemporaryDirectory(prefix="pong-patch-preflight-") as temp:
            root = Path(temp)
            manifest_path = root / "full-manifest.xml"
            series_path = root / "series.json"
            patch_dir = root / "patches"
            patch_dir.mkdir()

            manifest_path.write_bytes(fetch_bytes(f"{RAW_ROOT}/pong-a17-full-known-good.xml", MAX_PATCH_BYTES))
            series_path.write_bytes(fetch_bytes(f"{RAW_ROOT}/patches/series.json", MAX_PATCH_BYTES))
            projects, remotes, default_remote = manifest_projects(manifest_path)
            validate_patch_series_manifest(series_path, manifest_path)
            series = json.loads(series_path.read_text(encoding="utf-8"))

            for entry in series:
                patch_name = entry["patch"]
                patch_bytes = fetch_bytes(f"{RAW_ROOT}/patches/{quote(patch_name)}", MAX_PATCH_BYTES)
                if hashlib.sha256(patch_bytes).hexdigest() != entry["sha256"]:
                    raise ValidationError(f"Patch checksum mismatch: {patch_name}")
                (patch_dir / patch_name).write_bytes(patch_bytes)

            for entry in series:
                checkout = entry["project"]
                project = projects.get(checkout)
                if project is None:
                    raise ValidationError(f"Patch target missing from manifest: {checkout}")
                if project.get("revision") != entry["revision"]:
                    raise ValidationError(f"Patch target SHA mismatch: {checkout}")

                project_dir = root / "targets" / checkout
                project_dir.mkdir(parents=True)
                source_jobs = []
                file_entries = entry["files"]
                for file_entry in file_entries:
                    relative = safe_relative_path(file_entry.get("path"), checkout)
                    before = file_entry.get("before")
                    if before is None:
                        missing_target = project_dir.joinpath(*relative.parts)
                        if missing_target.exists():
                            raise ValidationError(f"Expected new file already exists: {checkout}/{relative}")
                        continue
                    url, kind = source_url(
                        project, remotes, default_remote, entry["revision"], str(relative)
                    )
                    source_jobs.append((file_entry, url, kind))

                with concurrent.futures.ThreadPoolExecutor(max_workers=MAX_WORKERS) as pool:
                    futures = [
                        pool.submit(fetch_source_file, (url, kind))
                        for _, url, kind in source_jobs
                    ]
                    downloaded = [future.result() for future in futures]

                for (file_entry, _, _), payload in zip(source_jobs, downloaded):
                    expected = file_entry["before"]
                    actual = hashlib.sha256(payload).hexdigest()
                    if actual != expected:
                        raise ValidationError(
                            f"Base file SHA-256 mismatch: {checkout}/{file_entry['path']}; "
                            f"expected {expected}, got {actual}"
                        )
                    destination = project_dir.joinpath(*PurePosixPath(file_entry["path"]).parts)
                    destination.parent.mkdir(parents=True, exist_ok=True)
                    destination.write_bytes(payload)
                    total_source_bytes += len(payload)
                    if total_source_bytes > MAX_TOTAL_SOURCE_BYTES:
                        raise ValidationError(
                            f"Patch preflight source files exceed {MAX_TOTAL_SOURCE_BYTES} bytes"
                        )

                patch_path = patch_dir / entry["patch"]
                run_patch_check(project_dir, patch_path, file_entries)
                print(
                    f"PASS {checkout}@{entry['revision']}: "
                    f"{len(file_entries)} base/after states verified; disposable patch apply passed"
                )

            print(f"PASS patch preflight: {len(series)} patches; 101 before/after file states verified")
            print(f"INFO source bytes fetched: {total_source_bytes}")
            print("LIMITATION: patches were applied only to disposable snapshots; no full repositories, LFS payloads, "
                  "vendor binaries, build outputs or device images were downloaded.")
    except (ValidationError, OSError, json.JSONDecodeError, KeyError, TypeError,
            concurrent.futures.CancelledError, subprocess.TimeoutExpired) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
