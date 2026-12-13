# Nothing OS 5.0 for Nothing Phone (2)

An independent community engineering project exploring a maintainable Android 17 / Nothing OS 5.0-based experience for the Nothing Phone (2), codename **pong**.

> **Status: Upstream evaluation.** A community Nothing OS 5.0 port now exists for Phone (2): NothingExtended. This repository does not contain that ROM and does not produce a flashable build.

## Project goals

- Evaluate and document the available community Nothing OS 5.0 port for Phone (2).
- Establish a traceable, reproducible source and patch workflow.
- Preserve Phone (2)-specific hardware functionality and daily-driver reliability.
- Develop and validate device-specific fixes and enhancements where source access permits.
- Keep development infrastructure free to use.
- Publish artifacts only when their provenance, licensing, integrity, and device compatibility have been checked.

## Device

| Property | Value |
|---|---|
| Device | Nothing Phone (2) |
| Device codename | `pong` |
| SoC | Qualcomm Snapdragon 8+ Gen 1 |
| Target | Android 17 / Nothing OS 5.0 community-based development |

## Current findings

Nothing's official Nothing OS 5.0 rollout excludes Phone (2), which has reached the end of major OS-version support. Our project therefore remains an independent community effort.

**NothingExtended R1.0.1** is a reported community port for Phone (2). Public community reporting describes it as a port of the Phone (3) Nothing OS 5.0 / Android 17 system, using Phone (2) Nothing OS 4.1 vendor, kernel and firmware components. It is a useful candidate for evaluation, not proof that this repository can reproduce the build from source.

Reported limitations include unlocked-bootloader Play Integrity failures, unverified VoLTE/Wi-Fi Calling across carriers, possible proximity-sensor issues on some units, and Phone (3)-specific features that are unavailable on Phone (2). NFC issues were reported in an earlier release and reportedly addressed later; this must be retested rather than assumed fixed. See [the upstream audit](docs/UPSTREAM-AUDIT.md).

## Build and infrastructure constraints

The current GitHub-hosted free runners are suitable for lightweight repository validation, scripts, metadata, small component experiments and documentation checks. They are not a viable full Android ROM build environment. We will not pretend a lightweight CI workflow builds a ROM.

A full source build remains blocked until we verify both:
1. A canonical, legally usable and sufficiently complete source baseline (including device-specific sources and required proprietary dependencies); and
2. A genuinely free cloud compute environment with adequate CPU, RAM, disk, runtime and permitted usage.

No paid compute, paid APIs, paid storage or usage-billed services should be introduced.

## Repository layout

```text
.github/workflows/   Lightweight repository validation
docs/                Architecture, upstream audit, build notes and roadmap
manifest/            Future pinned source manifest (after upstream verification)
device/              Future device configuration / references
patches/             Project-owned patches
scripts/             Validation and development utilities
tests/               Lightweight project checks
```

## Safety and release policy

- This repository is not a ROM, installer, recovery image, or ready-to-flash package.
- Do not flash any artifact unless a release is explicitly marked flashable and includes verified device requirements, checksums, installation instructions, and recovery guidance.
- Unlocking the bootloader normally wipes user data.
- Never relock the bootloader while running a modified or incompatible build.
- Keep a complete backup and a known-good stock recovery path.
- Do not publish proprietary Nothing firmware, vendor blobs, applications or third-party ROM packages unless redistribution is explicitly permitted.
- Never describe a binary-only port as reproducible from source.

## Disclaimer

This is an independent, experimental community project. It is not affiliated with or endorsed by Nothing Technology Limited. Android, AOSP, Nothing OS and Nothing product names identify the technologies and target device.
