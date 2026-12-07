# Build and development guide

## Current state

This repository is in its initialization stage. It does not yet contain a complete Android source manifest, device tree, kernel source, vendor blobs, or a flashable ROM.

## Cloud validation

The repository's GitHub Actions workflow runs lightweight checks on GitHub-hosted Linux runners. It validates the expected project files and shell scripts. It does not sync Android source or compile a ROM.

To run it manually:
1. Open the repository's **Actions** tab.
2. Select **Project validation**.
3. Select **Run workflow**.

It also runs on pushes to `main` and pull requests targeting `main`.

## Requirements before a ROM build can be attempted

- Verified upstream ROM source and exact revision.
- Verified `pong` device tree, kernel source, vendor configuration and proprietary dependency extraction procedure.
- Exact firmware/vendor base requirements.
- Supported build host architecture and OS.
- Complete build dependencies and documented versions.
- Sufficient compute, memory, free disk and uninterrupted runtime.
- License review for source and redistribution of output artifacts.

## Why GitHub-hosted free runners are not used for full builds

The standard public Linux runner has 4 CPUs, 16 GB RAM and 14 GB SSD. This is insufficient for a normal full Android ROM source sync and compilation. Build outputs and source trees need substantially more disk, and compilation needs more memory and CPU.

Do not work around this by splitting a single Android build into arbitrary small jobs: Android's build graph and intermediate outputs require a coherent workspace. A distributed build would need a deliberately configured distributed build system and still needs adequate worker and storage resources.

## Future local reproduction

Once the upstream source is verified, its official build instructions should be documented here, including:
- exact repo manifest and pinned revisions;
- required host OS and packages;
- proprietary blob extraction source and method;
- build target and commands;
- expected output files;
- checksums and signing procedure;
- recovery and rollback procedure.

No flash commands are provided until the exact upstream package and device instructions have been independently verified.