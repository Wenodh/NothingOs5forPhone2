# Project architecture

## Principles

1. **Provenance first:** every adopted source, binary, patch and firmware dependency must have a recorded origin, revision and license or redistribution status.
2. **Device correctness:** Phone (2) is pong; never mix configuration or firmware from another Nothing device.
3. **Reproducibility:** pin source revisions and document build inputs before claiming a reproducible build.
4. **Incremental development:** validate metadata and small components before attempting system integration.
5. **Free infrastructure:** do not introduce paid runners, paid APIs, paid storage or usage-billed services.
6. **Daily-driver reliability:** telephony, NFC/UPI, camera, Glyph, sensors, encryption, battery and recovery are release gates.

## Current baseline assessment

- **NothingExtended:** first-party page declares Phone (2), Android 17 / Nothing OS 5.0, Nothing OS 4.1 B4.1 vendor/kernel and KernelSU Next. The page currently shows no latest build or security patch and says the install package is not public yet. A secondary report describes R1.0.1, but that artifact is not independently verified.
- **Preferred Android 17 source candidate:** Szmazwidi/android_device_nothing_Pong branch lineage-24.0 is a community/development bring-up for Phone (2), explicitly not an official LineageOS-supported device tree. It includes a full resolved manifest snapshot pinning 1,245 projects and a patch bundle for local changes across 13 projects. Its maintainer reports a successful build, but the snapshot notes say a new clean build of the packaged recipe has not been performed.
- **Pong-Development Android 17 source set:** public branch 17 repositories also exist for device, vendor, kernel, modules and kernel device trees. These are useful upstream components and audit references; do not combine their branch heads with the LineageOS 24.0 snapshot without checking compatibility.
- **Vendor licensing:** community vendor trees contain proprietary binary APK/JAR/library files. Public availability is not a redistribution license. Do not copy these binaries into this repository or public releases; investigate local extraction/provisioning from matching stock firmware/device and applicable terms.
- **Setup scripts and patches:** do not run upstream setup scripts blindly. The reviewed Pong-Development script deletes target directories, clones mutable branches and pipes a remote script to Bash. Review the Szmazwidi snapshot helper and all 13 project patches before use.
- **Nothing official kernel/device tree:** NothingOSS/android_kernel_msm-5.10_nothing_sm8475 is public and includes a GPL-2.0 WITH Linux-syscall-note COPYING file. Its documented Phone (2) source drops are OS 2.0.1–2.0.4. It is not a complete Android 17 ROM source baseline.
- **Decision:** evaluate the LineageOS 24.0 snapshot as the source-build foundation. It can yield a LineageOS-based Android 17 community ROM, not Nothing OS 5.0. Keep NothingExtended as a reference candidate unless its source and build path become available.

See [the Android 17 source audit](ANDROID-17-SOURCE-AUDIT.md) and [the NothingExtended upstream audit](UPSTREAM-AUDIT.md).

## Proposed layers

- **System baseline:** LineageOS 24.0 / Android 17 source snapshot for initial bring-up, subject to independent clean-build reproduction. A genuine Nothing OS 5.0 system baseline requires a separately verified lawful source/port path.
- **Device integration:** Phone (2) device tree, kernel, kernel modules, kernel device trees, HALs, vendor interfaces, firmware requirements, proprietary blobs and hardware configuration.
- **Nothing experience:** compatible Nothing applications, resources, overlays, launcher and system customizations, subject to licensing and compatibility. This is not equivalent to the Nothing OS system framework.
- **Project patches:** project-owned changes separated by subsystem with rationale and upstream attribution.
- **Validation:** static checks, manifest checks, build metadata checks and physical-device test plans.
- **Release:** checksums, provenance, known issues and explicit installation/recovery instructions.

## Free cloud CI boundary

GitHub Actions public runners are suitable for lightweight checks, scripts, metadata, small component experiments and documentation validation. They are not a viable full Android ROM build environment. Do not download a huge source tree only to fail for disk or memory.

The community build notes recommend an x86-64 Linux host with about 64 GB RAM and 400 GB free disk. A full ROM build remains blocked until a genuinely free cloud compute option with adequate CPU, RAM, disk, runtime and permitted usage is verified. A free tier is not assumed sufficient merely because it exists.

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
- Pin every repository by immutable commit SHA; a branch name alone is not a reproducible input.
- Keep proprietary firmware/vendor files out of Git unless redistribution is explicitly permitted.
- Do not mirror third-party ROM ZIPs without permission.
- Do not claim a binary-only port can be rebuilt from source.
- Keep third-party notices and attribution with redistributed components.
