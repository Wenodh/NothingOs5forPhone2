# Nothing OS 5.0 for Nothing Phone (2)

An independent community engineering project exploring a maintainable Android 17 / Nothing OS 5.0-based experience for the Nothing Phone (2), codename **pong**.

> **Status: Project initialization.** This repository is not an ROM, installer, recovery image, or ready-to-flash package. No flashable build is currently produced here.

## Project goals

- Investigate and document the available community Nothing OS 5.0 ports for Phone (2).
- Establish a traceable, reproducible source and patch workflow.
- Preserve Phone (2)-specific hardware functionality.
- Develop and validate device-specific fixes and enhancements.
- Keep development infrastructure free to use.
- Publish artifacts only when their provenance, licensing, integrity, and device compatibility have been checked.

## Device

| Property | Value |
|---|---|
| Device | Nothing Phone (2) |
| Device codename | `pong` |
| SoC | Qualcomm Snapdragon 8+ Gen 1 |
| Target | Android 17 / Nothing OS 5.0 community-based development |

## Important status and limitations

Nothing does not officially provide Nothing OS 5.0 for Phone (2). This project is independent and is not affiliated with or endorsed by Nothing Technology Limited.

A community port may be useful as a reference or binary baseline, but it is not automatically a reproducible source tree. Before adopting any upstream work, we must verify the exact developer repository, source availability, license, required firmware/vendor base, installation instructions, and known issues.

**The current GitHub-hosted free runners are not capable of compiling a complete Android ROM from source.** Our initial GitHub Actions workflow therefore performs repository checks only. It will not pretend to build a ROM or consume resources attempting an impossible build.

## Repository layout

```text
.github/workflows/   Lightweight repository validation
docs/                Architecture, build notes, compatibility and roadmap
manifest/            Future pinned source manifest (after upstream verification)
device/              Future device configuration / references
patches/             Project-owned patches
scripts/             Validation and development utilities
tests/               Lightweight project checks
```

Directories will become tracked as files are added.

## Development roadmap

See [docs/ROADMAP.md](docs/ROADMAP.md) for milestones and [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) for the proposed design.

## Safety

- Do not flash anything from this repository unless a release is explicitly marked flashable and includes verified device requirements, checksums, installation instructions, and recovery guidance.
- Unlocking the bootloader normally wipes user data.
- Never relock the bootloader while running a modified or incompatible build.
- Keep a complete backup and a known-good stock recovery path.
- Do not publish proprietary Nothing firmware, vendor blobs, or applications unless redistribution is permitted.

## Contributions

See [CONTRIBUTING.md](CONTRIBUTING.md). All upstream sources and third-party components must be attributed and their licenses respected.

## Disclaimer

This is an independent, experimental community project. Android, AOSP, Nothing OS, and Nothing product names are used only to identify the technologies and target device.