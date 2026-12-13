# Source snapshot verification

This project evaluates the community [LineageOS 24.0 / Android 17 Phone (2) source snapshot](https://github.com/Szmazwidi/android_device_nothing_Pong/tree/lineage-24.0) as a candidate foundation. It is not an official LineageOS 24.0 device port and is not a Nothing OS 5.0 source port.

## Pinned upstream input

Automated CI verifies this immutable upstream device-tree commit:

`3e84d58862728242c8802d785df6c21eec414ed8`

The pinned files are:
- [Full resolved manifest](https://github.com/Szmazwidi/android_device_nothing_Pong/blob/3e84d58862728242c8802d785df6c21eec414ed8/manifests/pong-a17-full-known-good.xml)
- [Phone (2) overlay manifest](https://github.com/Szmazwidi/android_device_nothing_Pong/blob/3e84d58862728242c8802d785df6c21eec414ed8/manifests/pong-a17-known-good.xml)
- [Patch series](https://github.com/Szmazwidi/android_device_nothing_Pong/blob/3e84d58862728242c8802d785df6c21eec414ed8/manifests/patches/series.json)
- [Snapshot notes](https://github.com/Szmazwidi/android_device_nothing_Pong/blob/3e84d58862728242c8802d785df6c21eec414ed8/manifests/README.md)

The upstream snapshot describes 1,245 pinned project revisions, a nine-project Phone (2) overlay and 13 patch files. The overlay revisions are an exact subset of the full manifest by checkout path, repository name and commit SHA. All 13 patch target paths and revisions are also checked against the full manifest.

## Automated verification

Two scripts provide separate responsibilities:

### Offline validator

`scripts/validate_source_snapshot.py` uses only the Python standard library. It checks:
- XML parsing, expected project counts and immutable 40-character commit SHAs;
- unique checkout paths and safe project paths;
- repeated repository names at distinct checkout paths (valid in repo manifests);
- device overlay membership and exact name/revision agreement with the full manifest;
- patch-series JSON structure, unique projects and patch filenames;
- patch-file existence and SHA-256 equality;
- safe relative paths and before/after file-state SHA-256 metadata.

Run it against local files:

```bash
python3 scripts/validate_source_snapshot.py \
  --manifest ../pong-a17-audit/pong-a17-full-known-good.xml \
  --expected-projects 1245 \
  --overlay ../pong-a17-audit/pong-a17-known-good.xml \
  --series ../pong-a17-audit/patches/series.json \
  --patch-dir ../pong-a17-audit/patches \
  --expected-patches 13

python3 -m unittest discover -s scripts/tests -v
```

### Pinned upstream CI check

`scripts/verify_pinned_upstream_snapshot.py` downloads only the XML manifest files, JSON patch index and patch text from the immutable commit above. It stores them in a temporary directory and invokes the offline validator. It has per-file and total download caps.

CI does **not**:
- clone or sync the 1,245 Git repositories;
- fetch Git LFS payloads;
- execute upstream setup or patch scripts;
- apply patches to a full Android source checkout;
- download ROM ZIPs, firmware or proprietary vendor binaries;
- build or flash an operating system.

A separate project-owned preflight fetches only the 101 changed base files, verifies their before hashes, applies each patch inside an isolated temporary file snapshot, and checks the resulting after hashes. It does not create a full repository checkout.

The pinned snapshot check is intentionally small enough for a GitHub-hosted free runner. The successful workflow run for commit `e0c80a5d76888ff9760f68091db8de47986a6617` reported: 1,245 manifest projects passed; all nine overlay entries matched; all 13 patch files matched their SHA-256 values; all 101 file-state records passed; and 480,820 bytes of metadata/patch text were fetched. [View the successful workflow](https://github.com/Wenodh/NothingOs5forPhone2/actions/runs/49149919000). Its result validates the pinned metadata and patch archive checksums, not the availability of all remote Git objects.

## Current upstream observations

The full manifest was fetched from the pinned commit and structurally inspected: it contains 1,245 project entries, each with a 40-character revision, and no duplicate checkout paths. Repository names do repeat at distinct paths; the validator explicitly permits that valid manifest pattern. The nine overlay entries were compared against the full manifest and their path, repository name and revision values matched.

The patch series describes 13 distinct projects and 101 affected-file state records. The pinned-upstream CI step has verified all 13 patch bytes against their recorded SHA-256 values, all 101 file-state records, and all 13 target revisions against the full manifest.

## Patch review and outstanding risk

Static inspection is not equivalent to applying and testing the changes. The patch bundle includes:
- product package-list changes in `build/make`;
- Android 17 FCM 6 compatibility-matrix registration;
- build-system, input dispatcher, Settings API and LineageParts compatibility edits;
- seven SELinux compatibility ignore entries, which require a security-policy review;
- a Settings backup-label resource change across 85 locale overlays plus the default resource (86 files), which requires UI/behavior validation;
- a Dolby source change accompanied by extensive CRLF-to-LF line-ending churn;
- vendor availability declarations for XMP Toolkit, Google Highway and Skia.

The upstream `apply-snapshot.py` helper first checks all project HEADs, patch checksums and each file's before/after hash state. For pending patches it runs `git apply --check` before applying any patch, then checks resulting file hashes. Our `scripts/verify_pinned_patch_preflight.py` independently reproduced the changed-file part of that process without executing the upstream helper: all 13 patches passed, all 101 before/after file-state hashes matched, and 446,240 bytes of base source files were fetched. Patches were applied only inside disposable temporary snapshots. [Successful workflow](https://github.com/Wenodh/NothingOs5forPhone2/actions/runs/49151329762). This proves patch mechanics against the pinned changed files, not full-tree build correctness, semantic security or runtime behavior.

## Git commit object spot-check

A separate redirect-aware workflow checks the nine Phone (2) overlay revisions and all GitHub-hosted patch target revisions through redirect-aware public GitHub commit pages. The successful commit-object workflow checked 18 exact GitHub commit SHAs, including the redirected Dolby repository, plus three exact AOSP Gitiles commits. This covers 21 unique device/patch-target commit objects, not all 1,245 projects or any Git LFS payload. [View successful workflow](https://github.com/Wenodh/NothingOs5forPhone2/actions/runs/49150537998). This is a targeted check, not a verification of all 1,245 project objects.

The static patch review is recorded in [PATCH-REVIEW.md](PATCH-REVIEW.md). It identifies the Settings backup-label substitution and LineageParts touch-progress hook as behavior risks that require full build/UI validation. It also clarifies that the seven SELinux entries are in a versioned compatibility-ignore file, not runtime `allow` rules.

The vendor tree's six explicit Git LFS pointer files were validated, and the Git LFS batch endpoint returned download actions for all six objects. Their declared payload total is 436,562,944 bytes; no payload was downloaded. See [VENDOR-LFS-AUDIT.md](VENDOR-LFS-AUDIT.md) and [the successful workflow](https://github.com/Wenodh/NothingOs5forPhone2/actions/runs/49150831585). This does not establish payload checksum integrity or permission to redistribute proprietary binaries.

## What successful validation does not prove

A successful metadata workflow does not establish:
- availability of all 1,245 Git commit objects or Git LFS payloads;
- source-host permanence or future fetchability;
- license grants for proprietary blobs or firmware;
- that the patches compile or behave correctly;
- a clean reproducible Android build;
- bootability or hardware functionality on a physical Phone (2);
- that the resulting ROM contains Nothing OS 5.0.

The official [LineageOS Phone (2) build guide](https://lineageos.github.io/lineage_wiki/devices/Pong/build/) currently documents supported branches 22.2, 23.0 and 23.2. The 24.0 candidate remains an unofficial community bring-up. The official guide recommends 64 GB RAM and 400 GB free storage for modern builds; GitHub-hosted free runners are not a full-build solution.

## Next gates

1. Complete the Gitiles check for the three AOSP patch targets and retain the successful log.
2. Verify the vendor repository's Git LFS pointer metadata and determine which proprietary LFS payloads are required; do not mirror or redistribute them.
3. Review manifest remotes, project overrides, `copyfile`/`linkfile` entries and all nine device projects.
4. Confirm proprietary dependency extraction, firmware provenance and redistribution restrictions.
5. Resolve the Settings label and LineageParts hook behavior, and validate the FCM/VINTF matrix and removed product packages.
6. Only then attempt a clean source sync/build on verified, genuinely free infrastructure with sufficient CPU, memory, disk and runtime.

Do not run the separate Pong-Development setup script as-is; its destructive directory cleanup, mutable branch clones and remote script execution were identified in the source audit. Do not flash any output as part of metadata validation.
