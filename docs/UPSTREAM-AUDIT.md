# Upstream audit — NothingExtended for Phone (2)

**Audit date:** 2026-12-13  
**Target:** Nothing Phone (2), codename `pong`

## 1. First-party NothingExtended page

Project page: https://nothingextended.vericen.me/download/pong/  
Support/community: https://t.me/nothingextended

The first-party page identifies:
- Device: Phone (2), `pong`.
- System: Nothing OS 5.0 / Android 17.
- Vendor and kernel: Nothing OS 4.1, build family B4.1.
- Root integration: KernelSU Next.

**Critical availability discrepancy:** as checked on 13 December 2026, the first-party page displays a dash for latest build and security patch, a dash for the install package, and explicitly says the install package is "Not public yet". It displays an OTA zip link for existing installations, but we have not verified that the file is accessible, current, signed or accompanied by a checksum. The page's changelog section is also blank.

A secondary article reports NothingExtended R1.0.1 released 18 October 2026, with a September 2026 security patch, based on Phone (3) Nothing OS 5.0 C5.0 and Phone (2) Nothing OS 4.1 vendor/kernel/firmware. A 4PDA thread also describes R1.0 and its reported bases. These are useful leads, but they do not override the current first-party page's missing install artifact and are not sufficient to verify a reproducible build.

References:
- First-party project page: https://nothingextended.vericen.me/download/pong/
- Secondary report: https://nothingtec.com/en/nothing-os-5-0-nothing-phone-2-nothingextended/
- Community thread: https://4pda.to/forum/index.php?showtopic=1074202&st=940

## 2. Source availability and licensing

No canonical NothingExtended Git source repository, Android manifest, device-tree repository, vendor repository, complete build instructions or explicit project license was discoverable from the first-party download page and linked support page during this audit. This is **not proof that no source exists**; it means we must ask the maintainer and verify before adopting it.

Nothing's official GitHub organization publishes:
https://github.com/NothingOSS/android_kernel_msm-5.10_nothing_sm8475

Repository description: Phone (2) kernel source and device tree. The checked `COPYING` file identifies GPL-2.0 WITH Linux-syscall-note. Its README/release notes document Phone (2) source releases for Nothing OS 2.0.1 through 2.0.4. This is a useful official device-source component, but not a complete Android 17 / Nothing OS 5.0 tree, does not itself provide all proprietary vendor blobs, and does not establish the source used by NothingExtended.

The repository's GitHub metadata reports a generic "Other / NOASSERTION" repository license field, while the kernel COPYING file contains the Linux kernel's GPL-2.0 WITH Linux-syscall-note terms. Treat individual files and components according to their own license notices; do not infer a blanket license for the whole ROM or vendor material.

## 3. Technical model reported by upstream

The first-party page says the install package writes:
- NothingExtended system partitions and a boot image with root.
- Phone (2) stock vendor-side partitions from its Nothing OS 4.1 base.
- Firmware from the same base, including bootloader, modem, TrustZone and other partitions.

The page states that initial installation requires bootloader and critical-partition unlocking and that the process wipes data. It warns not to relock the bootloader while NothingExtended is installed. The page also describes a return-to-stock path using full official Nothing OS 4.1 firmware, but this has not been independently tested by this project.

**We do not publish or endorse flashing commands.** These upstream details are recorded to understand the risk and required recovery planning, not as installation instructions.

## 4. Reported limitations — verify independently

The first-party page currently lists:
- Phone (3)-specific features such as Glyph Matrix and Flip to Record disabled.
- Essential Space and Essential Recorder removed because Phone (2) lacks the Essential Key.
- Play Integrity device-level checks fail with an unlocked bootloader.
- VoLTE and Wi-Fi Calling not verified on every carrier.
- Proximity sensor may fail to turn the screen off during calls on some units.

A secondary report says an earlier NFC activation issue was fixed in R1.0.1. This needs independent testing; do not assume all NFC payment flows work.

For an India-based daily driver, required tests include UPI/banking apps, NFC payments, carrier-specific VoLTE/Wi-Fi Calling, camera, Glyph, sensors, encryption, battery and OTA/rollback behavior.

## 5. Decision

**Status: reference candidate only — not adopted as a source/build baseline.**

Before adoption, obtain from the maintainer:
1. Current install package and OTA artifact URLs, exact build IDs, SHA-256 hashes and signing/provenance information.
2. Complete changelog and security patch level for the currently available build.
3. Canonical Git repositories for system modifications, device tree, kernel changes and build manifests.
4. Build instructions, pinned revisions and a successful clean-build record.
5. License/redistribution terms for every source and binary component.
6. Exact required vendor/firmware base and a verified recovery/rollback procedure.

If NothingExtended is binary-only, we may study it as a reference but must not mirror or redistribute it. A source-based project would need a lawful, complete AOSP/community ROM baseline, Phone (2) device integration and separately licensed Nothing applications/resources. The official Phone (2) kernel source alone is not enough.

## 6. Project constraints

- Free-only infrastructure; no paid compute, APIs, storage or usage-billed services.
- GitHub Actions remains for lightweight CI only.
- No proprietary firmware, vendor blobs or third-party ROM packages in this repository unless redistribution is explicitly permitted.
- No flashable release until source/artifact provenance, device tests, checksums, installation and rollback procedures are verified.
