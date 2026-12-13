# Android 17 resolved manifest structure audit

**Pinned upstream:** `Szmazwidi/android_device_nothing_Pong`  
**Commit:** `3e84d58862728242c8802d785df6c21eec414ed8`

## Full manifest

The resolved manifest contains 1,245 projects and uses two HTTPS remotes:

| Remote | Fetch root | Purpose |
|---|---|---|
| `github` | `https://github.com/` | LineageOS/community projects |
| `aosp` | `https://android.googlesource.com` | AOSP platform projects |

The default remote is `github`, with default upstream branch `refs/heads/lineage-24.0`. AOSP projects explicitly select the `aosp` remote and pin Android 17 tag-derived commit SHAs. Every project entry has a pinned 40-character SHA revision. No unknown remote references were found.

The full resolved manifest contains:
- 1,245 `project` entries;
- 23 `linkfile` directives;
- 1 `copyfile` directive;
- no `include`, `extend-project` or `remove-project` directives;
- one `contactinfo` metadata element (`bugurl="go/repo-bug"`).

All 24 link/copy source and destination paths are safe relative paths, and no destination path is duplicated. These directives create top-level links/copies from files within their owning project checkouts. The validator checks their metadata paths but cannot prove that each source file exists without syncing the corresponding repositories.

The repo manifest's `contactinfo` is metadata, not an executable hook. The `go/repo-bug` value is an upstream shorthand and is not treated as a verified public support URL.

## Phone (2) overlay

The nine-project overlay declares its own HTTPS GitHub remote and includes one `remove-project` directive for `hardware/qcom-caf/sm8450/display`, followed by the Phone (2) community display repository at the same checkout path. This is an intentional replacement of the base LineageOS display project, not an extra parallel checkout. The overlay's nine project revisions match the resolved full manifest by checkout path, repository name and SHA.

## Validator coverage

`scripts/validate_source_snapshot.py` now validates:
- unique remote names, HTTPS fetch roots and default/explicit remote references;
- unique project checkout paths and immutable SHA revisions;
- safe relative paths for `linkfile`, `copyfile` and `remove-project` metadata;
- unique `linkfile`/`copyfile` destinations;
- explicit failure for unresolved `include` and `extend-project` directives, which this resolved-snapshot validator does not expand;
- overlay project membership and exact name/revision matching;
- every patch target path and revision against the full manifest.

This is a structural metadata audit. It does not execute repo-tool directives, create symlinks, download projects or verify that linked source files exist in remote trees.
