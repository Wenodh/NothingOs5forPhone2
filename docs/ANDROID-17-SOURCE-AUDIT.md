# Android 17 Phone (2) source audit

**Audit date:** 2026-12-13  
**Device:** Nothing Phone (2), codename pong  
**Candidate source set:** Pong-Development, branch 17

## Executive result

A public Android 17-era Phone (2) source set is available. It materially improves the feasibility of building an AOSP/community ROM for pong, but it does **not** establish that NothingExtended or Nothing OS 5.0 can be reproduced from source.

The candidate set contains a device tree, vendor tree, kernel, kernel modules, kernel device trees and a setup script. The device product makefile inherits LineageOS common product configuration (vendor/lineage/config/common_full_phone.mk), so the source set is Lineage-style integration. The target system ROM manifest and exact Android 17 branch/revision still need to be selected and validated.

## Repositories and observed revisions

| Component | Repository | Branch | Observed revision / date | Assessment |
|---|---|---|---|---|
| Device tree | https://github.com/Pong-Development/device_nothing_Pong | 17 | f9110cad94128529b8f2c20a5699f6d69003dda3 — 2026-12-11 | Current device-specific integration; README and source files carry Apache-2.0 SPDX notices. |
| Vendor tree | https://github.com/Pong-Development/vendor_nothing_Pong | 17 | e2291422d0763fd7ddd7480e50d9f705ce04d5bd — 2026-09-22 | Contains proprietary APKs, JARs, libraries and configuration. Do not mirror or redistribute absent explicit permission. |
| Kernel | https://github.com/Pong-Development/kernel_nothing_sm8475 | 17 | 70bae1ef22e550583cdce91324928c85cc54b3db — 2026-12-10 | Phone (2) SM8475 kernel branch; latest commit merges Linux 5.10.276. Audit kernel license files/notices before modification or redistribution. |
| Kernel modules | https://github.com/Pong-Development/kernel_nothing_sm8475-modules | 17 | 312817cc27301e3d9b25c960614cc39e71086146 — 2026-11-22 | Separate module source; pin and validate with the matching kernel. |
| Kernel device trees | https://github.com/Pong-Development/kernel_nothing_sm8475-devicetrees | 17 | 66839227c6c4f220a93529585854211af58794b5 — 2026-10-15 | Separate kernel device-tree repository; pin with matching kernel/modules. |
| Setup script | https://github.com/Pong-Development/setup_script | 17 | Script reviewed on 2026-12-13 | Useful repository inventory, not a verified reproducible manifest. |

These are observed public branch heads at audit time, not signed release tags. Commits are not shown as GitHub-verified signatures in the API responses. Pinning these SHAs is necessary but not sufficient for provenance.

## Compatibility findings

### Device tree

The device tree includes Phone (2)-specific configuration for audio, display, camera, fingerprint/UDFPS, charging, NFC, overlays and Nothing framework compatibility. Its lineage_Pong.mk product file inherits device/nothing/Pong/device.mk and vendor/lineage/config/common_full_phone.mk.

This is clear evidence that this product configuration is intended for a Lineage-style build environment. It is not evidence that the tree is compatible with NothingExtended's system modifications or a Nothing OS 5.0 proprietary system image.

The tree contains extract-files.py, intended to extract device proprietary dependencies from a source device/firmware. That is preferable to copying unlicensed blobs into this project, subject to applicable firmware and software terms.

### Vendor tree

The branch contains a large proprietary/ hierarchy with binary APK, JAR and shared-library files. Public availability on GitHub does not itself grant redistribution rights. Do not copy these files into this repository, publish them in releases, or assume that the repository's presence constitutes a license grant.

For local build feasibility, investigate the device's supported extraction workflow from the user's own matching stock firmware/device. Keep extracted files out of this public repository unless rights are explicitly established.

### Kernel and modules

The kernel branch is active and recently updated. The kernel, modules and device-tree repositories must be pinned as a compatible set. Do not combine their branch names or revisions by assumption; check build configuration, module ABI and the device tree's expected kernel source paths before a build.

### Setup script security and reproducibility

The setup script is not suitable for blind execution in CI or on a development machine without modification. The reviewed script:

- deletes target directories using rm -rf before cloning;
- clones mutable branch names rather than immutable commit SHAs;
- downloads and pipes a remote KernelSU setup script directly to Bash;
- fetches and cherry-picks an external compatibility patch;
- mixes branch 17 and branch 16 dependencies for some components.

Use it only as a repository inventory. Recreate the source checkout with explicit, reviewed URLs and immutable SHAs; inspect every external patch and script before running it. Do not run the setup script as-is.

## What this source set enables

- A credible starting point for evaluating an Android 17 AOSP/Lineage-style build for Phone (2).
- A project-owned device integration/patch set, subject to source-level license review.
- Local extraction of required proprietary dependencies from a legally obtained matching stock firmware/device, subject to applicable terms.
- Static validation of device configuration and source manifests.

## What remains unproven / blocked

1. A candidate complete Android 17 / LineageOS 24.0 manifest snapshot is now identified in the Szmazwidi Phone (2) device-tree repository. It pins 1,245 projects, but its build recipe and source state have not been independently reproduced by this project.
2. No proof these trees are the source used by NothingExtended.
3. No source or build manifest for the Nothing OS 5.0 / NothingExtended system layer has been established.
4. Vendor binary redistribution permissions are not established.
5. Kernel/module/device-tree compatibility has not yet been tested with a clean build.
6. No free cloud machine with sufficient CPU, RAM, disk and runtime has been verified for a full Android build.
7. No build has been completed, booted or tested on physical Phone (2) hardware.

## Recommended direction

Keep NothingExtended as a reference candidate. The preferred source-build candidate is now the community LineageOS 24.0 / Android 17 snapshot described below, subject to a fresh clean-build reproduction, full license review, vendor blob handling and free build capacity. This would produce a LineageOS-based community ROM, not Nothing OS 5.0. Do not relabel it as Nothing OS 5.0.

The official Nothing Phone (2) kernel source remains a separate upstream reference; it does not replace the need to audit the current community kernel and its dependencies.


## Stronger source-build candidate: LineageOS 24.0 / Android 17

Repository: https://github.com/Szmazwidi/android_device_nothing_Pong  
Branch: lineage-24.0  
Observed branch head at audit time: 3e84d58862728242c8802d785df6c21eec414ed8 (2026-10-31)

The repository README explicitly identifies this as a community/development bring-up for Nothing Phone (2), Android 17 / LineageOS 24.0, and states that it is **not an official LineageOS-supported device tree**. This is more complete than the standalone Pong-Development branch-17 inventory because it includes a source manifest strategy and a captured patch bundle.

### Manifest and pinned device components

The repository includes:
- manifests/pong-a17.xml — tracking manifest;
- manifests/pong-a17-known-good.xml — nine Pong-specific projects pinned to commit SHAs;
- manifests/pong-a17-full-known-good.xml — a full resolved snapshot of 1,245 projects;
- manifests/patches/series.json and patch files — captured local changes across 13 projects / 101 files;
- manifests/apply-snapshot.py — a helper that checks project revisions and SHA-256 file states before applying the patch series.

The base platform is LineageOS/android branch lineage-24.0, pinned in the full snapshot to commit ad6b6d6bfc16cb0cd3c39db18685a72a6a43985a. GitHub reports that platform manifest commit as signature-verified. The nine device-side projects in the known-good overlay are pinned as follows:

| Component | Repository | Pinned revision |
|---|---|---|
| Device tree | Szmazwidi/android_device_nothing_Pong | c9425ecc64ac12e9fd1dc040c5a119d4e23d865a |
| Vendor tree | Szmazwidi/android_vendor_nothing_Pong | 98f9d0c45cc65c85700b5c4d060d40f212777ade |
| Kernel | Szmazwidi/android_kernel_nothing_sm8475 | 8b2c0753904d99b4d340ace6b0ba64961a6dfe0c |
| Kernel modules | Pong-Development/kernel_nothing_sm8475-modules | d34593c143cae9f3fd0419fc0f2c88d51c1eca2e |
| Kernel device trees | Nothing-phone-2-Development/android_kernel_nothing_sm8475-devicetrees | 4b06eb8d7c0bbc548a5f3336ac201e4fb29ccaf8 |
| Dolby | Pong-Development/hardware_dolby | d3f3d0e1e009bc1faebc9e4c4209e216777aa326 |
| Qualcomm display | Pong-Development/hardware_qcom-caf_sm8450_display | 030e10b9e8ab9c40d26c9560dc8649417ff0dc05 |
| Glyph Adapter | Pong-Development/packages_apps_GlyphAdapter | 9f43981b04189d8ec2026673153fb807b4b74b7c |
| Paranoid Glyph | Pong-Development/packages_apps_ParanoidGlyph | 81443b0faebc7290c240a6f1b00ddc0c3fc39965 |

The full snapshot pins all platform projects and includes the manifest's copyfile/linkfile entries. Its support README says the source checkout was captured on 2026-09-14 and the maintainer had a successful build at that time. It also explicitly says a new clean build of the packaged recipe had **not** been performed. This is a maintainer-reported build result, not an independently reproduced result.

### Official support boundary

The current LineageOS Phone (2) build wiki lists official supported branches 22.2, 23.0 and 23.2. It does not list 24.0. The 24.0 tree must therefore be treated as an unofficial community bring-up, consistent with its own README.

References:
- Community Android 17 device tree and build notes: https://github.com/Szmazwidi/android_device_nothing_Pong/tree/lineage-24.0
- Full known-good manifest: https://github.com/Szmazwidi/android_device_nothing_Pong/blob/lineage-24.0/manifests/pong-a17-full-known-good.xml
- Snapshot notes: https://github.com/Szmazwidi/android_device_nothing_Pong/blob/lineage-24.0/manifests/README.md
- Official LineageOS Phone (2) build guide: https://lineageos.github.io/lineage_wiki/devices/Pong/build/
- Official LineageOS manifest: https://github.com/LineageOS/android/tree/lineage-24.0

### Build and provenance caveats

The community README states that a source archive/build existed on the maintainer's local machine, but the repository currently has no GitHub releases and no GitHub Actions runs. A new build using the published full manifest and patch bundle has not been independently completed here.

The README describes a 64 GB RAM / 400 GB free-disk host recommendation for the build. That rules out treating ordinary free GitHub-hosted runners as a viable full-build environment. We still need to identify a genuinely free machine with sufficient x86-64 resources and acceptable runtime.

The vendor tree uses Git LFS for proprietary camera libraries and includes other proprietary Nothing/Qualcomm binaries. Do not mirror these blobs or include them in this project. Any local build must establish the applicable rights and use a lawful extraction/provisioning method. The snapshot helper itself should be reviewed, and the 13-project patch series should be inspected before execution; no third-party scripts or patches have been executed by this project.

### Initial static review of the 13-project patch bundle

The published patch series was inspected at a content level. The changes are source/build compatibility edits rather than an installer or binary payload. The initial scan found no obvious shell execution, network fetch, credential material or destructive filesystem commands embedded in the patch files.

Notable changes that still require validation in a clean checkout:
- Android build/product package list adjustments and a null-safe Soong config lookup.
- Android 17 FCM 6 compatibility-matrix addition and associated build registration.
- A Lineage compatibility library dependency addition.
- Settings-provider and LineageParts API compatibility edits.
- Seven additional SELinux compatibility ignore entries; these need security-policy review.
- A vendor/lineage settings label replacement across 86 locale files, changing the backup-settings label resource to a privacy-settings label; verify the intended UI behavior.
- A Dolby patch that normalizes CRLF to LF across a 768-line Kotlin file (768 removed and 768 added lines), alongside the intended small source fix. This creates noisy churn and should be reviewed carefully.
- Vendor availability declarations for XMP Toolkit, Google Highway and Skia libraries.

The checksum-aware apply helper uses Python and git subprocess calls without shell=True and checks project HEADs, patch hashes and before/after file hashes before applying. This is a useful safety property, but it does not replace semantic review or a clean build. No helper or patch was executed by this project.

### Decision update

This is currently the strongest source-based Android 17 candidate found for Phone (2). It can support a LineageOS 24.0 community ROM bring-up if its full snapshot is independently reproduced. It does not provide the Nothing OS 5.0 system layer, NothingExtended source, or rights to redistribute proprietary vendor files. The target must remain described accurately as a LineageOS-based Android 17 community ROM unless a lawful Nothing OS 5.0 source/port path is separately established.


## Independent verification tooling added to the project

The project now contains `scripts/validate_source_snapshot.py`, a standard-library-only offline validator, plus unit tests under `scripts/tests/`. It accepts a local full manifest, optional device overlay, patch-series JSON and patch directory. It validates pinned SHA syntax, duplicate project identities/paths, safe relative paths, patch-series structure, patch SHA-256 and before/after file-state hash metadata.

The CI workflow now runs Python syntax compilation and unit tests. It deliberately does not fetch or sync the 1,245-project Android source tree and does not execute the upstream patch helper.

The pinned full manifest and patch archive have now been downloaded into temporary CI workspaces and validated: 1,245 project entries, nine overlay entries, 13 patch checksums, 101 file-state records and 13 patch target revisions. A separate disposable preflight verified and applied all 13 patches against the exact 101 changed base files, then matched every after hash. This is not a full Android source sync/build and does not prove availability of all 1,245 Git objects, LFS payload integrity, license compliance, compilation or device functionality.

See [SOURCE-SNAPSHOT-VERIFICATION.md](SOURCE-SNAPSHOT-VERIFICATION.md) for the exact local invocation and limitations.


## Pinned snapshot structure and automated checks (2026-12-14)

The source snapshot is now pinned in our verification tooling to upstream device-tree commit `3e84d58862728242c8802d785df6c21eec414ed8`, rather than relying on a moving branch name for CI inputs.

A direct structural inspection of the immutable full manifest found 1,245 project entries with 40-character commit revisions and no duplicate checkout paths. Repository names legitimately repeat at different checkout paths in this manifest; the validator was corrected to permit that pattern and now rejects duplicate checkout paths instead. The nine entries in `pong-a17-known-good.xml` were compared against the full manifest: all nine checkout paths, repository names and commit revisions match.

The patch index contains 13 distinct project entries and 101 file-state records. CI now fetches only the pinned XML manifests, JSON index and listed patch text files into a temporary directory. It checks the actual patch file SHA-256 values against `series.json`, and checks the overlay against the full manifest. The workflow does not clone/sync full source repositories, fetch LFS payloads, execute the upstream helper, apply patches to a complete Android checkout or download vendor/firmware binaries. A separate step applies patches only to disposable snapshots containing the changed files. The pinned-upstream metadata check verified all 13 patch SHA-256 values, all 101 file-state records, the 1,245-project manifest and nine-project overlay. The patch preflight fetched 446,240 bytes of base source files and verified all before/after hashes. [Latest full validation workflow](https://github.com/Wenodh/NothingOs5forPhone2/actions/runs/49151329762).

### Remaining patch review gates

- `system/sepolicy`: seven entries are added to a versioned compatibility-ignore file. AOSP documents this as indicating no matching type in an older vendor policy, not as a runtime `allow` rule. Confirm each type and run the compatibility test.
- `vendor/lineage`: 85 locale overlays plus the default resource (86 files) replace the Settings backup label with the privacy settings title. This is a likely wording regression; validate the resource and UI.
- `hardware/dolby`: normalized comparison shows only a trailing comma as the semantic delta; the remaining 768-line diff is CRLF-to-LF churn.
- `build/make`: removes the Android ranging package and vendor tracing descriptor from product package lists. Confirm the target product does not depend on these components.
- `hardware/interfaces`: introduces an Android 17 FCM 6 compatibility matrix and registration. Validate against the device's VINTF/FCM requirements.

The upstream helper performs revision and file-state preflight, verifies patch checksums, runs `git apply --check` for pending patches before applying any patch, and checks post-apply hashes. This project did not execute that helper; instead, its own preflight independently fetched the 101 changed base files at pinned commits, verified before hashes, applied the patch files in isolated temporary directories, and verified all after hashes. A full source checkout and Android build remain separate gates.

The official [LineageOS Phone (2) build guide](https://lineageos.github.io/lineage_wiki/devices/Pong/build/) currently lists branches 22.2, 23.0 and 23.2. Therefore, this LineageOS 24.0 device bring-up remains unofficial even though the platform branch is Android 17. The official guide's modern build requirements also reinforce that free GitHub-hosted runners are not a suitable full-build host.


### Device and patch-target commit availability spot-check

The redirect-aware CI check resolved all 18 unique GitHub-hosted commits among the nine device-overlay projects and 13 patch targets, including `Pong-Development/hardware_dolby`. It also resolved the three AOSP-hosted patch target commits through Gitiles. The successful check is recorded in [workflow run 49150537998](https://github.com/Wenodh/NothingOs5forPhone2/actions/runs/49150537998). This verifies 21 selected commit objects, not every one of the 1,245 manifest projects or any Git LFS payload. The validator also checks all 13 patch target revisions against the full manifest.

The detailed static review and disposable preflight result are in [PATCH-REVIEW.md](PATCH-REVIEW.md). See also the [resolved manifest structure audit](MANIFEST-STRUCTURE-AUDIT.md) and [vendor Git LFS audit](VENDOR-LFS-AUDIT.md).
