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

1. No verified complete Android 17 ROM manifest or system source baseline has yet been pinned for this project.
2. No proof these trees are the source used by NothingExtended.
3. No source or build manifest for the Nothing OS 5.0 / NothingExtended system layer has been established.
4. Vendor binary redistribution permissions are not established.
5. Kernel/module/device-tree compatibility has not yet been tested with a clean build.
6. No free cloud machine with sufficient CPU, RAM, disk and runtime has been verified for a full Android build.
7. No build has been completed, booted or tested on physical Phone (2) hardware.

## Recommended direction

Keep NothingExtended as a reference candidate while evaluating a source-based Android 17 community ROM foundation using the Pong-Development device integration as one candidate. Do not call that foundation Nothing OS 5.0. First choose and pin a compatible Android 17 system manifest, audit licenses and proprietary extraction, and confirm free build capacity. Only then attempt a reproducible build.

The official Nothing Phone (2) kernel source remains a separate upstream reference; it does not replace the need to audit the current community kernel and its dependencies.
