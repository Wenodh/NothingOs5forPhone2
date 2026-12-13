# Nothing OS 5.0 for Nothing Phone (2)

An independent community engineering project exploring a maintainable Android 17 / Nothing OS 5.0-based experience for the Nothing Phone (2), codename **pong**.

> **Status: upstream and source verification.** A public Android 17-era Phone (2) device source set has been identified, but it is Lineage-style device integration, not a verified Nothing OS 5.0 source port. NothingExtended remains a reference candidate; its current first-party download page does not expose a current install build and says the install package is not public yet. This repository does not contain a ROM or produce a flashable build.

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

The public [Pong-Development](https://github.com/Pong-Development) source set has an Android 17 branch containing a Phone (2) device tree, vendor tree, kernel, kernel modules and kernel device trees. The device product configuration inherits LineageOS common product configuration, so this is a candidate for an Android 17 AOSP/Lineage-style build—not proof of a Nothing OS 5.0 source port.

The vendor tree contains proprietary binaries. Public repository visibility does not grant redistribution rights; these files must not be copied into this repository or its releases without explicit permission. The setup script is not run as-is because it deletes target directories, uses mutable branches and pipes a remote script to Bash. Its repository list is used only as an audit lead.

See [the Android 17 source audit](docs/ANDROID-17-SOURCE-AUDIT.md) for repository URLs, observed commit SHAs, compatibility findings and blockers.

## Open-source device components

Nothing's official GitHub organization publishes `android_kernel_msm-5.10_nothing_sm8475`, described as Phone (2) kernel source and device tree. Its COPYING file identifies GPL-2.0 WITH Linux-syscall-note. Its visible release notes describe the Phone (2) OS 2.0.1 through 2.0.4 source drops; this is useful but older device-source material, not a complete Android 17 / Nothing OS 5.0 source tree or proprietary vendor package.

## Build and infrastructure constraints

GitHub-hosted free runners are suitable for lightweight repository validation, scripts, metadata and documentation checks. They are not a viable full Android ROM build environment. We will not pretend a lightweight CI workflow builds a ROM.

A full source build remains blocked until we verify:
1. A complete, legally usable Android 17 system source baseline and manifest.
2. Compatible device/kernel/module revisions and a lawful proprietary dependency extraction process.
3. A genuinely free cloud compute environment with adequate CPU, RAM, disk, runtime and permitted usage.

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
