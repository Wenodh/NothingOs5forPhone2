# Nothing OS 5.0 for Nothing Phone (2)

An independent community engineering project exploring a maintainable Android 17 / Nothing OS 5.0-based experience for the Nothing Phone (2), codename **pong**.

> **Status: source evaluation.** A community Android 17 / LineageOS 24.0 source snapshot for Phone (2) has been identified and pinned to an immutable upstream commit. It includes a 1,245-project resolved manifest and 13 patch files. The source is an unofficial development bring-up, not a verified Nothing OS 5.0 source port. This repository does not contain a ROM or produce a flashable build.

## Goals

- Evaluate the NothingExtended Phone (2) port and other Android 17 community sources.
- Establish traceable source, binary and firmware provenance.
- Preserve Phone (2)-specific hardware functionality and daily-driver reliability.
- Develop project-owned fixes only where source access and licensing permit.
- Keep development infrastructure free to use.
- Publish artifacts only after provenance, licensing, integrity, compatibility and recovery have been checked.

## Device

| Property | Value |
|---|---|
| Device | Nothing Phone (2) |
| Codename | `pong` |
| SoC | Qualcomm Snapdragon 8+ Gen 1 |
| Target | Android 17 / Nothing OS 5.0 community-based development |

## Upstream findings

NothingExtended's first-party page identifies Phone (2) / `pong`, Nothing OS 5.0 / Android 17, Nothing OS 4.1 B4.1 vendor/kernel and KernelSU Next. However, at the time of this audit, its page shows no latest build number, no security patch value, no install-package link and states that the install package is not public yet. The OTA link is shown, but availability and artifact integrity have not been independently verified.

A secondary report describes an R1.0.1 release dated 18 October 2026, based on Phone (3) Nothing OS 5.0 C5.0 with Phone (2) Nothing OS 4.1 vendor/kernel/firmware. Treat this as a reported release, not a verified downloadable/reproducible artifact. No canonical NothingExtended source repository or complete build manifest has been established from the project's linked public pages.

See [the NothingExtended upstream audit](docs/UPSTREAM-AUDIT.md).

## Android 17 Phone (2) source candidate

The strongest source-build candidate found so far is [Szmazwidi/android_device_nothing_Pong](https://github.com/Szmazwidi/android_device_nothing_Pong/tree/lineage-24.0), a community/development bring-up for Android 17 / LineageOS 24.0. Its audited snapshot is pinned to commit `3e84d58862728242c8802d785df6c21eec414ed8` and includes a full resolved manifest with 1,245 project entries, a nine-project Phone (2) overlay and a 13-patch source-state bundle covering 101 file-state records. The overlay revisions match the full manifest. Automated CI fetched 480,820 bytes of text inputs from the immutable commit and successfully verified all 1,245 manifest entries, all nine overlay revisions and all 13 patch SHA-256 values (101 file-state records). [See the successful workflow](https://github.com/Wenodh/NothingOs5forPhone2/actions/runs/49149919000).

The source README records a maintainer-reported build, but explicitly says a new clean build of the packaged recipe has not been performed. This is not an official LineageOS-supported Android 17 device tree. The official Phone (2) build guide currently lists LineageOS branches 22.2, 23.0 and 23.2; 24.0 remains an unofficial community bring-up.

The source set includes a Phone (2) device tree, vendor tree, kernel, kernel modules, kernel device trees and related HAL/Glyph components. The vendor tree contains proprietary binaries; public repository visibility does not grant redistribution rights. Do not copy these files into this repository or releases without explicit permission.

This would be a LineageOS-based Android 17 community ROM—not Nothing OS 5.0. It may provide the device foundation for further work, but the Nothing OS 5.0 system layer and NothingExtended source have not been established. The source setup scripts and patch bundle require review before execution.

See [the Android 17 source audit](docs/ANDROID-17-SOURCE-AUDIT.md), [source snapshot verification](docs/SOURCE-SNAPSHOT-VERIFICATION.md), [static patch review](docs/PATCH-REVIEW.md), [resolved manifest structure audit](docs/MANIFEST-STRUCTURE-AUDIT.md) and [vendor Git LFS audit](docs/VENDOR-LFS-AUDIT.md).

## Source verification tooling

The repository contains:
- `scripts/validate_source_snapshot.py`: offline standard-library validator for local manifest, overlay, patch-series and SHA-256 metadata.
- `scripts/verify_pinned_upstream_snapshot.py`: bounded download of XML/JSON/patch text from one immutable upstream commit, followed by offline validation.
- `scripts/verify_pinned_patch_preflight.py`: fetches only the 101 changed base files, verifies their hashes, and applies patches only to disposable temporary snapshots before checking all resulting hashes.
- `scripts/verify_pinned_git_objects.py`: checks the selected device and patch-target commit objects across GitHub and AOSP Gitiles.
- `scripts/verify_vendor_lfs_metadata.py`: checks six pinned LFS object records and LFS batch availability without downloading their payloads.
- `scripts/tests/`: unit tests for manifest, overlay and patch validation.

GitHub Actions runs syntax checks, unit tests, metadata verification, selected commit checks, LFS metadata checks and disposable patch preflight. It does not sync/clone all 1,245 Android repositories, fetch Git LFS payloads, execute upstream setup scripts, apply patches to a full Android source checkout, download ROM/firmware/vendor binaries or build Android. A successful patch preflight validates only the changed-file snapshots and their hashes; it is not a full build or device test.

## Open-source device components

Nothing's official GitHub organization publishes `android_kernel_msm-5.10_nothing_sm8475`, described as Phone (2) kernel source and device tree. Its COPYING file identifies GPL-2.0 WITH Linux-syscall-note. Its visible release notes describe the Phone (2) OS 2.0.1 through 2.0.4 source drops; this is useful but older device-source material, not a complete Android 17 / Nothing OS 5.0 source tree or proprietary vendor package.

## Build and infrastructure constraints

A full Android 17 build requires a substantial x86-64 Linux host. The community snapshot documentation recommends around 64 GB RAM and 400 GB free disk space. GitHub-hosted free runners are suitable for lightweight repository validation, scripts, metadata and documentation checks—not a full ROM build.

A source build remains blocked until we verify:
1. All pinned Git objects and required Git LFS objects are fetchable.
2. The patch bundle is validated and reviewed in a clean source checkout.
3. A lawful proprietary dependency extraction/provisioning process.
4. A genuinely free cloud compute environment with adequate CPU, RAM, disk, runtime and permitted usage.

No paid compute, paid APIs, paid storage or usage-billed services should be introduced.

## Safety and release policy

- This repository is not a ROM, installer, recovery image or ready-to-flash package.
- Do not flash an artifact unless a release is explicitly marked flashable and includes verified device requirements, checksums, installation instructions and recovery guidance.
- NothingExtended's current documented installation flow requires bootloader and critical-partition unlock and writes firmware including bootloader/modem partitions. This is a high-risk operation; this project does not provide installation instructions.
- Never relock the bootloader while running modified firmware.
- Keep proprietary firmware, vendor blobs, applications and third-party ROM packages out of Git unless redistribution is explicitly permitted.
- Never describe a binary-only port as reproducible from source.

## Disclaimer

This is an independent, experimental community project. It is not affiliated with or endorsed by Nothing Technology Limited. Android, AOSP, Nothing OS and Nothing product names identify the technologies and target device.
