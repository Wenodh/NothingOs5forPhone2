# Upstream audit — NothingExtended for Phone (2)

**Audit date:** 2026-12-13  
**Target:** Nothing Phone (2), codename `pong`

## Official support position

Nothing's official Nothing OS 5.0 rollout page explicitly excludes Phone (2), which has reached the end of major software support. Nothing OS 5.0 is Android 17. This project is therefore an independent community effort, not an official update.

Official reference: https://my.nothing.tech/nothing-os

## Community candidate

Public reporting identifies **NothingExtended R1.0.1** as an unofficial Nothing OS 5.0 / Android 17 port for Phone (2). The reported construction is:

- System: Nothing OS 5.0 C5.0 from Phone (3), Android 17.
- Device-side base: Phone (2) Nothing OS 4.1 vendor, kernel and firmware.
- Root integration: KernelSU Next.
- Installation/update: fastboot-based initial installation; an OTA path is reported for existing NothingExtended installations.

References:
- https://nothingtec.com/en/nothing-os-5-0-nothing-phone-2-nothingextended/
- https://4pda.to/forum/index.php?showtopic=1074202
- https://t.me/s/NothingPhone2Updates

These are secondary/community sources. The project has **not** independently verified the developer's canonical source repository, signed artifacts, license, complete changelog, exact installation package or reproducibility. Do not treat this audit as an installation guide.

## Reported caveats — require independent verification

- Play Integrity/device integrity checks reportedly fail with an unlocked bootloader; this may affect banking, payment, wallet and other integrity-sensitive apps.
- VoLTE and Wi-Fi Calling are not verified across all carriers.
- A proximity sensor issue during calls has been reported on some units.
- Phone (3)-specific hardware features such as Glyph Matrix and Flip to Record are not available on Phone (2).
- Essential Space / Essential Recorder availability may be limited by Phone (2)'s hardware and lack of an Essential Key.
- An NFC activation/payment issue was reported in an earlier release; later reporting says it was fixed. Verify on the exact current release and device.
- Bootloader unlock / critical partition handling and rollback procedures are high-risk. Follow only the current maintainer's exact, verified instructions; do not improvise fastboot commands.
- Community reports indicate returning to stock can be difficult when firmware packages do not match. A verified rollback path is a prerequisite before any installation recommendation.

## Decision

**Status: candidate for evaluation only — not adopted as a build source.**

Before choosing a development strategy, obtain and verify:
1. The maintainer's canonical project page and download host.
2. Complete changelog for the latest release and its exact build identifiers.
3. Source repositories for device tree, kernel, vendor configuration and build manifests, with licenses.
4. Artifact checksums/signing and provenance.
5. Exact required stock firmware/vendor version and installation/rollback instructions.
6. Independent user testing for India-specific UPI/banking apps, NFC, calls, VoLTE, Wi-Fi Calling, camera, Glyph, sensors and battery.

If the ROM is binary-only or its source/licensing cannot be verified, use it only as a research/reference artifact. Do not mirror or redistribute its package. Any project-owned source fork must be based on legally usable sources and must not include proprietary Nothing firmware or blobs without permission.

## Project scope clarification

The goal is not merely to rename or repackage a third-party ROM. The goal remains a maintainable Phone (2) experience with Nothing OS 5.0 features, device functionality, documented provenance and safe recovery. The free-only cloud infrastructure constraint remains unchanged.
