#!/usr/bin/env python3
"""Validate a local Android repo manifest snapshot and its patch-series metadata.

This tool is intentionally offline: it never downloads, clones, executes, or applies
third-party source. Run it against files you have independently obtained.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path, PurePosixPath

SHA1_RE = re.compile(r"^[0-9a-f]{40}$")
SHA256_RE = re.compile(r"^[0-9a-f]{64}$")


class ValidationError(ValueError):
    pass



def validate_manifest_metadata(path: Path) -> None:
    """Validate repo remotes and repo-tool file/link directives without executing them."""
    try:
        root = ET.parse(path).getroot()
    except (ET.ParseError, OSError) as exc:
        raise ValidationError(f"Cannot parse manifest metadata {path}: {exc}") from exc

    remotes: dict[str, str] = {}
    for remote in root.findall("remote"):
        name, fetch = remote.get("name"), remote.get("fetch")
        if not name or not fetch or name in remotes:
            raise ValidationError(f"{path}: remote needs a unique name and fetch URL")
        if not fetch.startswith("https://"):
            raise ValidationError(f"{path}: remote {name} must use HTTPS: {fetch}")
        remotes[name] = fetch

    default = root.find("default")
    default_remote = default.get("remote") if default is not None else None
    if default_remote and default_remote not in remotes:
        raise ValidationError(f"{path}: default references unknown remote: {default_remote}")

    for unsupported in ("include", "extend-project"):
        if root.findall(unsupported):
            raise ValidationError(
                f"{path}: {unsupported} is not supported by the resolved-snapshot validator"
            )

    destinations: set[str] = set()
    for index, project in enumerate(root.findall("project"), start=1):
        name = project.get("name") or f"project #{index}"
        remote_name = project.get("remote") or default_remote
        if remote_name and remote_name not in remotes:
            raise ValidationError(f"{path}: {name} references unknown remote: {remote_name}")
        for directive in list(project):
            if directive.tag not in ("linkfile", "copyfile"):
                continue
            label = f"{path}: {name} {directive.tag}"
            safe_relative_path(directive.get("src"), f"{label} src")
            destination = safe_relative_path(directive.get("dest"), f"{label} dest")
            if str(destination) in destinations:
                raise ValidationError(f"{label}: duplicate destination: {destination}")
            destinations.add(str(destination))

    for index, removal in enumerate(root.findall("remove-project"), start=1):
        label = f"{path}: remove-project #{index}"
        if removal.get("path"):
            safe_relative_path(removal.get("path"), f"{label} path")
        elif not removal.get("name"):
            raise ValidationError(f"{label}: expected path or name")


def read_project_records(path: Path) -> dict[str, tuple[str, str]]:
    """Return checkout path -> (repository name, pinned revision)."""
    try:
        root = ET.parse(path).getroot()
    except (ET.ParseError, OSError) as exc:
        raise ValidationError(f"Cannot parse manifest {path}: {exc}") from exc
    if root.tag != "manifest":
        raise ValidationError(f"{path}: root element must be <manifest>")
    validate_manifest_metadata(path)

    records: dict[str, tuple[str, str]] = {}
    for index, project in enumerate(root.findall("project"), start=1):
        name = project.get("name")
        revision = project.get("revision")
        project_path = project.get("path") or name
        if not name or not revision or not project_path:
            raise ValidationError(f"{path}: project #{index} needs name and revision")
        if not SHA1_RE.fullmatch(revision):
            raise ValidationError(
                f"{path}: {name} revision is not a pinned 40-character commit SHA: {revision}"
            )
        normalized = PurePosixPath(project_path)
        if (
            normalized.is_absolute()
            or ".." in normalized.parts
            or chr(92) in project_path
            or ":" in normalized.parts[0]
        ):
            raise ValidationError(f"{path}: unsafe project path: {project_path}")
        if project_path in records:
            raise ValidationError(f"{path}: duplicate project checkout path: {project_path}")
        records[project_path] = (name, revision)
    return records


def read_manifest(path: Path, expected_count: int | None) -> int:
    records = read_project_records(path)
    if expected_count is not None and len(records) != expected_count:
        raise ValidationError(
            f"{path}: expected {expected_count} projects, found {len(records)}"
        )
    return len(records)


def validate_overlay_subset(manifest_path: Path, overlay_path: Path) -> int:
    full = read_project_records(manifest_path)
    overlay = read_project_records(overlay_path)
    for checkout_path, (name, revision) in overlay.items():
        if checkout_path not in full:
            raise ValidationError(
                f"{overlay_path}: overlay path is absent from full manifest: {checkout_path}"
            )
        if full[checkout_path] != (name, revision):
            raise ValidationError(
                f"{overlay_path}: name/revision mismatch for {checkout_path}; "
                f"overlay={(name, revision)}, full={full[checkout_path]}"
            )
    return len(overlay)



def validate_patch_series_manifest(series_path: Path, manifest_path: Path) -> int:
    """Require every patch target to exist in the full manifest at the same SHA."""
    try:
        entries = json.loads(series_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise ValidationError(f"Cannot read patch series {series_path}: {exc}") from exc
    if not isinstance(entries, list):
        raise ValidationError(f"{series_path}: top-level JSON value must be an array")

    manifest = read_project_records(manifest_path)
    for index, entry in enumerate(entries, start=1):
        if not isinstance(entry, dict):
            raise ValidationError(f"{series_path}: entry #{index} must be an object")
        project_path = entry.get("project")
        revision = entry.get("revision")
        if not isinstance(project_path, str) or not isinstance(revision, str):
            raise ValidationError(f"{series_path}: entry #{index} has invalid project/revision")
        if project_path not in manifest:
            raise ValidationError(
                f"{series_path}: patch target is absent from full manifest: {project_path}"
            )
        manifest_revision = manifest[project_path][1]
        if revision != manifest_revision:
            raise ValidationError(
                f"{series_path}: revision mismatch for {project_path}; "
                f"patch={revision}, manifest={manifest_revision}"
            )
    return len(entries)


def safe_relative_path(value: object, label: str) -> PurePosixPath:
    if not isinstance(value, str) or not value:
        raise ValidationError(f"{label}: expected a non-empty relative path")
    path = PurePosixPath(value)
    if (
        path.is_absolute()
        or ".." in path.parts
        or str(path) in ("", ".")
        or chr(92) in value
        or ":" in path.parts[0]
    ):
        raise ValidationError(f"{label}: unsafe relative path: {value}")
    return path


def read_patch_series(series_path: Path, patch_dir: Path,
                      expected_patches: int | None) -> tuple[int, int]:
    try:
        entries = json.loads(series_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise ValidationError(f"Cannot read patch series {series_path}: {exc}") from exc
    if not isinstance(entries, list):
        raise ValidationError(f"{series_path}: top-level JSON value must be an array")

    projects: set[str] = set()
    patch_names: set[str] = set()
    file_count = 0
    for index, entry in enumerate(entries, start=1):
        label = f"{series_path}: entry #{index}"
        if not isinstance(entry, dict):
            raise ValidationError(f"{label}: expected an object")
        project = entry.get("project")
        revision = entry.get("revision")
        patch_name = entry.get("patch")
        expected_hash = entry.get("sha256")
        if not isinstance(project, str) or not project:
            raise ValidationError(f"{label}: missing project")
        safe_relative_path(project, label)
        if project in projects:
            raise ValidationError(f"{label}: duplicate project: {project}")
        projects.add(project)
        if not isinstance(revision, str) or not SHA1_RE.fullmatch(revision):
            raise ValidationError(f"{label}: revision must be a 40-character commit SHA")
        if (
            not isinstance(patch_name, str)
            or not patch_name
            or PurePosixPath(patch_name).name != patch_name
            or chr(92) in patch_name
        ):
            raise ValidationError(f"{label}: patch must be a plain filename")
        if patch_name in patch_names:
            raise ValidationError(f"{label}: duplicate patch filename: {patch_name}")
        patch_names.add(patch_name)
        if not isinstance(expected_hash, str) or not SHA256_RE.fullmatch(expected_hash):
            raise ValidationError(f"{label}: sha256 must be 64 lowercase hex characters")

        patch_path = patch_dir / patch_name
        if not patch_path.is_file():
            raise ValidationError(f"{label}: patch file does not exist: {patch_path}")
        actual_hash = hashlib.sha256(patch_path.read_bytes()).hexdigest()
        if actual_hash != expected_hash:
            raise ValidationError(f"{label}: SHA-256 mismatch for {patch_name}")

        files = entry.get("files")
        if not isinstance(files, list) or not files:
            raise ValidationError(f"{label}: files must be a non-empty array")
        seen_files: set[str] = set()
        for file_entry in files:
            if not isinstance(file_entry, dict):
                raise ValidationError(f"{label}: file state must be an object")
            rel = safe_relative_path(file_entry.get("path"), label)
            if str(rel) in seen_files:
                raise ValidationError(f"{label}: duplicate file path: {rel}")
            seen_files.add(str(rel))
            for state in ("before", "after"):
                digest = file_entry.get(state)
                if digest is not None and (
                    not isinstance(digest, str) or not SHA256_RE.fullmatch(digest)
                ):
                    raise ValidationError(f"{label}: {state} must be null or SHA-256")
            if file_entry.get("before") == file_entry.get("after"):
                raise ValidationError(f"{label}: before/after hashes must differ")
        file_count += len(files)

    if expected_patches is not None and len(entries) != expected_patches:
        raise ValidationError(
            f"{series_path}: expected {expected_patches} patches, found {len(entries)}"
        )
    return len(entries), file_count


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--manifest", type=Path, help="full resolved repo manifest XML")
    parser.add_argument("--expected-projects", type=int)
    parser.add_argument("--overlay", type=Path, help="optional pinned device overlay XML")
    parser.add_argument("--series", type=Path, help="optional patches/series.json")
    parser.add_argument("--patch-dir", type=Path, help="directory containing patch files")
    parser.add_argument("--expected-patches", type=int)
    args = parser.parse_args()

    try:
        if args.manifest:
            count = read_manifest(args.manifest, args.expected_projects)
            print(f"PASS manifest: {count} projects with unique checkout paths and pinned revisions")
        elif args.expected_projects is not None:
            raise ValidationError("--expected-projects requires --manifest")

        if args.overlay:
            count = read_manifest(args.overlay, None)
            if args.manifest:
                validate_overlay_subset(args.manifest, args.overlay)
                print(f"PASS overlay: {count} projects match the full manifest by path, name and SHA")
            else:
                print(f"PASS overlay: {count} projects with pinned revisions")
        if args.series or args.patch_dir or args.expected_patches is not None:
            if not args.series or not args.patch_dir:
                raise ValidationError("--series and --patch-dir must be supplied together")
            patches, files = read_patch_series(args.series, args.patch_dir, args.expected_patches)
            print(f"PASS patch series: {patches} patches, {files} file-state records; SHA-256 verified")
            if args.manifest:
                matched = validate_patch_series_manifest(args.series, args.manifest)
                print(f"PASS patch targets: {matched} project revisions match the full manifest")
        if not any((args.manifest, args.overlay, args.series)):
            raise ValidationError("provide --manifest, --overlay, and/or --series")
    except ValidationError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
