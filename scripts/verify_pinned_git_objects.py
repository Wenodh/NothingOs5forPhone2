#!/usr/bin/env python3
"""Verify selected immutable Git commit objects through GitHub's redirect-aware API.

Checks all Phone (2) overlay projects and all GitHub-hosted patch targets. AOSP
projects hosted on android.googlesource.com are reported separately and are not
silently treated as GitHub repositories. No repository is cloned and no LFS
payload, source archive, firmware or vendor binary is downloaded.
"""
from __future__ import annotations

import json
import sys
import tempfile
import xml.etree.ElementTree as ET
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import quote, urlparse
from urllib.request import Request, urlopen

from validate_source_snapshot import (
    ValidationError,
    read_project_records,
    validate_patch_series_manifest,
)

UPSTREAM_COMMIT = "3e84d58862728242c8802d785df6c21eec414ed8"
RAW_ROOT = (
    "https://raw.githubusercontent.com/Szmazwidi/"
    f"android_device_nothing_Pong/{UPSTREAM_COMMIT}/manifests"
)
MAX_FILE_BYTES = 8 * 1024 * 1024
MAX_API_CHECKS = 25


def fetch_bytes(url: str, limit: int = MAX_FILE_BYTES) -> bytes:
    request = Request(url, headers={"User-Agent": "NothingOs5forPhone2-source-audit/1.0"})
    try:
        with urlopen(request, timeout=30) as response:
            if response.status != 200:
                raise ValidationError(f"HTTP {response.status} fetching {url}")
            data = response.read(limit + 1)
    except (HTTPError, URLError, TimeoutError) as exc:
        raise ValidationError(f"Unable to fetch {url}: {exc}") from exc
    if len(data) > limit:
        raise ValidationError(f"Response exceeds {limit} bytes: {url}")
    return data


def parse_remotes(root: ET.Element) -> tuple[dict[str, str], str | None]:
    remotes = {
        node.get("name"): node.get("fetch", "")
        for node in root.findall("remote")
        if node.get("name")
    }
    default = root.find("default")
    default_remote = default.get("remote") if default is not None else None
    return remotes, default_remote


def github_repo_for_project(project: ET.Element, remotes: dict[str, str],
                            default_remote: str | None) -> str | None:
    name = project.get("name", "")
    remote_name = project.get("remote") or default_remote
    fetch = remotes.get(remote_name or "", "")
    parsed = urlparse(fetch)
    if parsed.hostname not in ("github.com", "www.github.com"):
        return None
    prefix = parsed.path.strip("/")
    repo_path = "/".join(part for part in (prefix, name.strip("/")) if part)
    if repo_path.endswith(".git"):
        repo_path = repo_path[:-4]
    pieces = repo_path.split("/")
    if len(pieces) != 2 or any(not piece for piece in pieces):
        raise ValidationError(f"Cannot safely map GitHub project name to owner/repo: {name}")
    return "/".join(pieces)


def project_records(path: Path) -> tuple[dict[str, ET.Element], dict[str, str], str | None]:
    try:
        root = ET.parse(path).getroot()
    except (ET.ParseError, OSError) as exc:
        raise ValidationError(f"Cannot parse {path}: {exc}") from exc
    if root.tag != "manifest":
        raise ValidationError(f"{path}: root element must be <manifest>")
    by_path: dict[str, ET.Element] = {}
    for project in root.findall("project"):
        name = project.get("name")
        checkout = project.get("path") or name
        if not name or not checkout:
            raise ValidationError(f"{path}: project missing name or path")
        if checkout in by_path:
            raise ValidationError(f"{path}: duplicate checkout path {checkout}")
        by_path[checkout] = project
    remotes, default_remote = parse_remotes(root)
    return by_path, remotes, default_remote



def gitiles_repo_for_project(project: ET.Element, remotes: dict[str, str],
                             default_remote: str | None) -> str | None:
    name = project.get("name", "")
    remote_name = project.get("remote") or default_remote
    fetch = remotes.get(remote_name or "", "")
    parsed = urlparse(fetch)
    if parsed.hostname != "android.googlesource.com":
        return None
    repo_path = "/".join(part for part in (parsed.path.strip("/"), name.strip("/")) if part)
    if not repo_path or ".." in repo_path.split("/"):
        raise ValidationError(f"Cannot safely map Gitiles project name: {name}")
    return repo_path


def verify_gitiles_commit(repo: str, revision: str) -> None:
    url = f"https://android.googlesource.com/{repo}/+log/{revision}?format=JSON&n=1"
    try:
        payload = fetch_bytes(url, 2 * 1024 * 1024).decode("utf-8")
        if payload.startswith(")]}'"):
            payload = payload.split("\n", 1)[1]
        data = json.loads(payload)
    except (ValidationError, UnicodeDecodeError, json.JSONDecodeError, IndexError) as exc:
        raise ValidationError(f"Gitiles cannot resolve {repo}@{revision}: {exc}") from exc
    commits = data.get("log", []) if isinstance(data, dict) else []
    if not commits or commits[0].get("commit") != revision:
        actual = commits[0].get("commit") if commits else None
        raise ValidationError(
            f"Gitiles commit mismatch for {repo}: requested {revision}, returned {actual!r}"
        )


def verify_commit(repo: str, revision: str) -> str:
    owner, name = repo.split("/", 1)
    url = (
        "https://api.github.com/repos/"
        f"{quote(owner, safe='')}/{quote(name, safe='')}/commits/{revision}"
    )
    request = Request(
        url,
        headers={
            "Accept": "application/vnd.github+json",
            "User-Agent": "NothingOs5forPhone2-source-audit/1.0",
            "X-GitHub-Api-Version": "2022-11-28",
        },
    )
    try:
        # urllib's default HTTP handler follows GitHub's 301/302 redirects.
        with urlopen(request, timeout=30) as response:
            final_url = response.geturl()
            if urlparse(final_url).hostname != "api.github.com":
                raise ValidationError(f"Unexpected API redirect host for {repo}: {final_url}")
            payload = json.loads(response.read(1024 * 1024 + 1).decode("utf-8"))
    except HTTPError as exc:
        if exc.code == 403:
            remaining = exc.headers.get("X-RateLimit-Remaining", "unknown")
            raise ValidationError(
                f"GitHub API denied commit check for {repo} (HTTP 403; "
                f"rate-limit remaining={remaining}). Retry after the limit resets."
            ) from exc
        raise ValidationError(f"GitHub cannot resolve {repo}@{revision}: HTTP {exc.code}") from exc
    except (URLError, TimeoutError, json.JSONDecodeError, UnicodeDecodeError) as exc:
        raise ValidationError(f"Unable to verify {repo}@{revision}: {exc}") from exc
    actual = payload.get("sha") if isinstance(payload, dict) else None
    if actual != revision:
        raise ValidationError(
            f"Commit mismatch for {repo}: requested {revision}, API returned {actual!r}"
        )
    return final_url


def main() -> int:
    try:
        with tempfile.TemporaryDirectory(prefix="pong-git-object-audit-") as temp:
            root = Path(temp)
            full_path = root / "full.xml"
            overlay_path = root / "overlay.xml"
            series_path = root / "series.json"
            full_path.write_bytes(fetch_bytes(f"{RAW_ROOT}/pong-a17-full-known-good.xml"))
            overlay_path.write_bytes(fetch_bytes(f"{RAW_ROOT}/pong-a17-known-good.xml"))
            series_path.write_bytes(fetch_bytes(f"{RAW_ROOT}/patches/series.json"))

            full_records = read_project_records(full_path)
            validate_patch_series_manifest(series_path, full_path)
            full_projects, full_remotes, full_default = project_records(full_path)
            overlay_projects, overlay_remotes, overlay_default = project_records(overlay_path)

            targets: dict[tuple[str, str], set[str]] = {}
            gitiles_targets: dict[tuple[str, str], set[str]] = {}
            other_targets: set[str] = set()

            for checkout, project in overlay_projects.items():
                repo = github_repo_for_project(project, overlay_remotes, overlay_default)
                revision = project.get("revision", "")
                if not repo:
                    gitiles_repo = gitiles_repo_for_project(project, overlay_remotes, overlay_default)
                    if gitiles_repo:
                        gitiles_targets.setdefault((gitiles_repo, revision), set()).add(f"device:{checkout}")
                    else:
                        other_targets.add(f"overlay:{checkout}")
                    continue
                targets.setdefault((repo, revision), set()).add(f"device:{checkout}")

            series = json.loads(series_path.read_text(encoding="utf-8"))
            for entry in series:
                checkout = entry["project"]
                project = full_projects.get(checkout)
                if project is None:
                    raise ValidationError(f"Patch target missing from full manifest: {checkout}")
                revision = entry["revision"]
                if project.get("revision") != revision:
                    raise ValidationError(f"Patch target revision mismatch: {checkout}")
                repo = github_repo_for_project(project, full_remotes, full_default)
                if not repo:
                    gitiles_repo = gitiles_repo_for_project(project, full_remotes, full_default)
                    if gitiles_repo:
                        gitiles_targets.setdefault((gitiles_repo, revision), set()).add(f"patch:{checkout}")
                    else:
                        other_targets.add(f"patch:{checkout}")
                    continue
                targets.setdefault((repo, revision), set()).add(f"patch:{checkout}")

            if len(targets) > MAX_API_CHECKS:
                raise ValidationError(
                    f"Refusing {len(targets)} GitHub API calls; safety cap is {MAX_API_CHECKS}"
                )

            for (repo, revision), labels in sorted(targets.items()):
                final_url = verify_commit(repo, revision)
                print(f"PASS {repo}@{revision} ({', '.join(sorted(labels))})")
            print(f"PASS GitHub commit objects: {len(targets)} exact SHA matches; redirects followed")
            for (repo, revision), labels in sorted(gitiles_targets.items()):
                verify_gitiles_commit(repo, revision)
                print(f"PASS android.googlesource.com/{repo}@{revision} ({', '.join(sorted(labels))})")
            print(f"PASS Gitiles commit objects: {len(gitiles_targets)} exact SHA matches")
            print(f"INFO unsupported remote targets deferred: {len(other_targets)}")
            print("LIMITATION: commit API availability does not prove full clone/LFS availability, "
                  "license rights, patch applicability, build success or device compatibility.")
    except (ValidationError, OSError, json.JSONDecodeError, KeyError, TypeError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
