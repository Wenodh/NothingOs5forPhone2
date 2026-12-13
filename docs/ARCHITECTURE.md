# Project architecture

## Principles

1. **Provenance first:** every adopted source, binary, patch and firmware dependency must have a recorded origin, revision and license or redistribution status.
2. **Device correctness:** Phone (2) is `pong`; never mix configuration or firmware from another Nothing device.
3. **Reproducibility:** pin source revisions and document build inputs before claiming a reproducible build.
4. **Incremental development:** validate metadata and small components before attempting system integration.
5. **Free infrastructure:** do not introduce paid runners, paid APIs, paid storage or usage-billed services.
6. **Daily-driver reliability:** telephony, NFC/UPI, camera, Glyph, sensors, encryption, battery and recovery are release gates.

## Current baseline assessment

- **NothingExtended:** first-party page declares Phone (2), Android 17 / Nothing OS 5.0, Nothing OS 4.1 B4.1 vendor/kernel and KernelSU Next. The page currently shows no latest build or security patch and says the install package is not public yet. A secondary report describes R1.0.1, but that artifact is not independently verified.
- **Nothing official kernel/device tree:** `NothingOSS/android_kernel_msm-5.10_nothing_sm8475` is public and includes a GPL-2.0 WITH Linux-syscall-note COPYING file. Its documented Phone (2) source drops are OS 2.0.1–2.0.4. It is not a complete Android 17 ROM source baseline.
- **Decision:** neither source baseline is yet sufficient to claim that we can reproduce NothingExtended. Do not fork or mirror a binary package before source, provenance and license checks.

## Proposed layers

- **System baseline:** a complete AOSP/community ROM source tree or a verifiably buildable Nothing OS port, selected only after source and licensing review.
- **Device integration:** Phone (2) device tree, kernel, vendor interfaces, firmware requirements, proprietary blobs and hardware configuration.
- **Nothing experience:** compatible Nothing applications, resources, overlays, launcher and system customizations, subject to licensing and compatibility.
- **Project patches:** project-owned changes separated by subsystem with rationale and upstream attribution.
- **Validation:** static checks, manifest checks, build metadata checks and physical-device test plans.
- **Release:** checksums, provenance, known issues and explicit installation/recovery instructions.

## Free cloud CI boundary

GitHub Actions public runners are suitable for lightweight checks, scripts, metadata, small component experiments and documentation validation. They are not a viable full Android ROM build environment. Do not download a huge source tree only to fail for disk or memory.

A full ROM build remains blocked until a genuinely free cloud compute option with adequate x86-64 CPU, RAM, disk, runtime and permitted usage is verified. A free tier is not assumed sufficient merely because it exists.

## Device validation gates

Test on the exact Phone (2) model/region:
- Boot, setup, encryption, reboot and recovery.
- Cellular data, calls, SMS, VoLTE and Wi-Fi Calling on relevant Indian carriers.
- NFC detection and payment flows; UPI and banking applications.
- Camera, video, microphone, speakers and Bluetooth audio.
- Glyph notifications, brightness and controls.
- Fingerprint, proximity, accelerometer, gyroscope, compass and other sensors.
- Wi-Fi, hotspot, GPS, USB and charging.
- Battery drain, thermal behavior, app compatibility and OTA updates.
- Play Integrity and app-specific policy behavior, reported honestly.

## Source and binary policy

- Record upstream URL, maintainer, revision/tag, audit date, license and source availability.
- Keep proprietary firmware/vendor files out of Git unless redistribution is explicitly permitted.
- Do not mirror third-party ROM ZIPs without permission.
- Do not claim a binary-only port can be rebuilt from source.
- Keep third-party notices and attribution with redistributed components.
