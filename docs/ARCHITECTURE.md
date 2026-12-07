# Project architecture

## Principles

1. **Provenance first:** every adopted source, binary, patch, and firmware dependency must have a recorded origin, revision, and license or redistribution status.
2. **Device correctness:** Phone (2) is `pong`; never mix configuration or firmware from another Nothing device.
3. **Reproducibility:** pin source revisions and document build inputs before claiming a reproducible build.
4. **Incremental development:** validate repository metadata and small components before attempting system integration.
5. **Free infrastructure:** do not introduce paid runners, paid APIs, paid storage, or usage-billed services.

## Proposed layers

- **Base:** a verified upstream community ROM/source baseline. No upstream project is selected until its canonical source and license are checked.
- **Device integration:** device tree, kernel, vendor interfaces, firmware requirements, proprietary blobs and hardware configuration for `pong`.
- **Experience:** compatible Nothing applications, resources, overlays, launcher and system customizations, subject to licensing and device compatibility.
- **Project patches:** changes maintained in this repository, separated by subsystem and documented with rationale.
- **Validation:** static checks, manifest checks, build metadata checks and device test plans.
- **Release:** signed/verified metadata, checksums, provenance, known issues and explicit installation/recovery instructions.

## Free cloud CI boundary

GitHub Actions on standard public Linux runners is suitable for lightweight checks, scripts, metadata, small APK/component experiments and documentation validation.

It is **not** the full ROM build environment. Standard public Linux runners currently provide 4 CPUs, 16 GB RAM and 14 GB SSD. Android source trees and output directories exceed these constraints. We will not add a workflow that downloads a huge source tree only to fail for disk or memory.

A full ROM build remains blocked until a genuinely free cloud compute option with adequate x86-64 CPU, RAM, disk, runtime, and permitted usage is verified. A free tier is not assumed to be sufficient merely because it exists.

## Source and binary policy

- Record upstream project URL, maintainer, revision/tag, date checked, license, and source availability.
- Keep proprietary firmware/vendor files out of Git unless redistribution is explicitly permitted.
- Do not mirror third-party ROM ZIPs without permission.
- Do not claim that a binary-only port can be rebuilt from source.
- Keep third-party notices and attribution with any redistributed component.

## Proposed release gates

A release must not be called stable or flashable until:
- exact device/codename and firmware prerequisites are documented;
- source and binary provenance are recorded;
- integrity checksums are generated;
- installation and rollback paths are independently reviewed;
- core hardware functions have been tested on physical Phone (2);
- known issues and unsupported features are disclosed;
- security patch level and build fingerprint are reported accurately.