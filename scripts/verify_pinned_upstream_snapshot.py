#!/usr/bin/env python3
"""Fetch and validate metadata from one immutable, public Android 17 source snapshot.

Only XML, JSON and patch text files are downloaded. This script never clones Git
repositories, fetches Git LFS payloads, executes upstream scripts, applies patches,
or downloads ROM/firmware/vendor binary artifacts.
"""
from __future__ import annotations

import json
import sys
import tempfile
from pathlib import Path, PurePosixPath
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

from validate_source_snapshot import (
    ValidationError,
    read_manifest,
    read_patch_series,
    validate_overlay_subset,
    validate_patch_series_manifest,
)

UPSTREAM_COMMIT = "3e84d58862728242c8802d785df6c21eec414ed8"
RAW_ROOT = (
    "https://raw.githubusercontent.com/Szmazwidi/"
    f"android_device_nothing_Pong/{UPSTREAM_COMMIT}/manifests"
)
EXPECTED_PROJECTS = 1245
EXPECTED_OVERLAY_PROJECTS = 9
EXPECTED_PATCHES = 13
MAX_FILE_BYTES = 8 * 1024 * 1024
MAX_TOTAL_BYTES = 16 * 1024 * 1024


def fetch_text(relative_path: str) -> bytes:
    path = PurePosixPath(relative_path)
    if path.is_absolute() or chr(92) in relative_path:
        raise ValidationError(f"Refusing unsafe upstream path: {relative_path}")
    url = f"{RAW_ROOT}/{relative_path}"
    request = Request(url, headers={"User-Agent": "NothingOs5forPhone2-source-audit/1.0"})
    try:
        with urlopen(request, timeout=30) as response:
            if response.status != 200:
                raise ValidationError(f"HTTP {response.status} while fetching {relative_path}")
            if not response.geturl().startswith("https://raw.githubusercontent.com/"):
                raise ValidationError(f"Unexpected download host for {relative_path}")
            data = response.read(MAX_FILE_BYTES + 1)
    except (HTTPError, URLError, TimeoutError) as exc:
        raise ValidationError(f"Unable to fetch pinned upstream file {relative_path}: {exc}") from exc
    if len(data) > MAX_FILE_BYTES:
        raise ValidationError(f"Upstream file exceeds {MAX_FILE_BYTES} bytes: {relative_path}")
    return data


def main() -> int:
    total_bytes = 0
    try:
        with tempfile.TemporaryDirectory(prefix="pong-a17-snapshot-") as temporary:
            root = Path(temporary)
            patch_dir = root / "patches"
            patch_dir.mkdir()

            manifest = root / "full-manifest.xml"
            overlay = root / "device-overlay.xml"
            series = patch_dir / "series.json"

            for relative, destination in (
                ("pong-a17-full-known-good.xml", manifest),
                ("pong-a17-known-good.xml", overlay),
                ("patches/series.json", series),
            ):
                payload = fetch_text(relative)
                total_bytes += len(payload)
                destination.write_bytes(payload)

            entries = json.loads(series.read_text(encoding="utf-8"))
            if not isinstance(entries, list):
                raise ValidationError("Upstream patch series must be a JSON array")
            for entry in entries:
                if not isinstance(entry, dict):
                    raise ValidationError("Upstream patch series contains a non-object entry")
                name = entry.get("patch")
                if (
                    not isinstance(name, str)
                    or not name
                    or PurePosixPath(name).name != name
                    or "\\\\" in name
                ):
                    raise ValidationError(f"Unsafe upstream patch filename: {name!r}")
                payload = fetch_text(f"patches/{name}")
                total_bytes += len(payload)
                if total_bytes > MAX_TOTAL_BYTES:
                    raise ValidationError(
                        f"Snapshot metadata exceeds total download cap of {MAX_TOTAL_BYTES} bytes"
                    )
                (patch_dir / name).write_bytes(payload)

            if total_bytes > MAX_TOTAL_BYTES:
                raise ValidationError(
                    f"Snapshot metadata exceeds total download cap of {MAX_TOTAL_BYTES} bytes"
                )

            project_count = read_manifest(manifest, EXPECTED_PROJECTS)
            overlay_count = read_manifest(overlay, EXPECTED_OVERLAY_PROJECTS)
            validate_overlay_subset(manifest, overlay)
            patch_count, file_count = read_patch_series(
                series, patch_dir, EXPECTED_PATCHES
            )
            validate_patch_series_manifest(series, manifest)

            print(f"PASS upstream commit: {UPSTREAM_COMMIT}")
            print(f"PASS full manifest: {project_count} projects; pinned SHA revisions and unique checkout paths")
            print(f"PASS device overlay: {overlay_count} projects; all match full manifest")
            print(f"PASS patch bundle: {patch_count} patches; {file_count} file-state records; all SHA-256 values match")
            print("PASS patch targets: all patch revisions match the full manifest")
            print(f"PASS download scope: {total_bytes} bytes of metadata and patch text only")
            print("LIMITATION: no full Git sync/LFS fetch or patch application to a complete source checkout; disposable changed-file patch preflight is a separate CI step. No source build, license grant, or device test was performed.")
    except (ValidationError, OSError, json.JSONDecodeError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
