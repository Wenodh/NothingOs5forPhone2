# Roadmap

## Milestone 0 — Repository foundation
- [x] Create public GitHub repository.
- [x] Add project scope, architecture, build constraints and compatibility checklist.
- [x] Add lightweight CI validation.
- [x] Confirm the documentation validation workflow passes.

## Milestone 1 — Upstream and source verification (in progress)
- [x] Identify the NothingExtended Phone (2) / pong first-party project page.
- [x] Record its declared Android 17 / Nothing OS 5.0 target and Nothing OS 4.1 B4.1 vendor/kernel base.
- [x] Compare first-party download-page state with secondary reporting of R1.0.1.
- [x] Identify Nothing's public Phone (2) kernel/device-tree repository and inspect its license and release notes.
- [x] Identify the Android 17 / LineageOS 24.0 Phone (2) community bring-up.
- [x] Find its full resolved 1,245-project manifest snapshot and nine-project pinned device overlay.
- [x] Record the 13-project / 101-file patch bundle and its checksum-based apply helper.
- [x] Confirm the Android 17 / LineageOS 24.0 device tree is explicitly unofficial and not listed in the official Phone (2) supported build branches.
- [x] Identify the separate Pong-Development Android 17 device/vendor/kernel source repositories.
- [x] Inspect the Pong-Development setup script and record unsafe/non-reproducible behavior; do not run it as-is.
- [x] Add an offline source-manifest and patch-metadata validator with unit tests.
- [x] Extend lightweight CI to compile and test the validator without syncing Android source.
- [x] Document safe local snapshot verification inputs, commands and limitations.
- [ ] Run the validator against the complete upstream 1,245-project manifest and actual patch bundle in a local audit workspace.
- [ ] Independently reproduce the LineageOS 24.0 full snapshot with a clean sync/build.
- [x] Perform an initial static-content review of all 13 patch files and the snapshot helper; no obvious embedded shell/network execution or credential material found.
- [ ] Validate the patch series in a clean source checkout; manually review SELinux additions, 86-locale resource changes and Dolby line-ending churn.
- [ ] Verify vendor LFS objects, proprietary blob provenance and applicable usage/redistribution terms.
- [ ] Verify exact stock firmware requirements and safe rollback path.
- [ ] Verify whether the NothingExtended install package and OTA are currently downloadable, and obtain hashes/signatures.
- [ ] Obtain maintainer confirmation of NothingExtended canonical source repositories, manifest and build instructions.
- [ ] Establish whether a genuine Nothing OS 5.0 system layer can be lawfully sourced or ported; do not call LineageOS a Nothing OS port.
- [ ] Verify genuinely free cloud compute with adequate x86-64 CPU, RAM, disk and runtime.
- [ ] Collect independent Phone (2) reports, especially India UPI/banking, NFC, VoLTE, Wi-Fi Calling, camera, Glyph, proximity, encryption and battery.

## Milestone 2 — Reproducible source baseline
- [ ] Select the baseline only after Milestone 1 gates pass.
- [ ] Pin the complete manifest and every device, kernel, module, HAL and vendor source revision by immutable commit SHA.
- [ ] Audit proprietary dependencies and blob extraction provenance; keep unlicensed binaries out of the public repository.
- [ ] Document the build environment and reviewed build commands.
- [ ] Reproduce a clean baseline build using verified free compute and retain build logs/provenance.

## Milestone 3 — Project changes
- [ ] Create subsystem-specific patches.
- [ ] Validate each change independently.
- [ ] Maintain upstream attribution and third-party notices.
- [ ] Do not redistribute proprietary components without permission.

## Milestone 4 — Device validation
- [ ] Boot and setup tests on physical Phone (2).
- [ ] Test calls, SMS, data, VoLTE and Wi-Fi Calling on relevant Indian carriers.
- [ ] Test NFC and UPI/banking apps; document Play Integrity behavior without bypass promises.
- [ ] Test camera, microphone, speakers, Bluetooth, Glyph, sensors, GPS, Wi-Fi, hotspot and charging.
- [ ] Test encryption, OTA, battery, thermal behavior, stability and recovery.
- [ ] Document unsupported features and known issues.

## Milestone 5 — Release
- [ ] Reproducible build provenance.
- [ ] Integrity checksums and release notes.
- [ ] Verified installation and rollback instructions.
- [ ] Clearly identify experimental versus stable status.

## Constraints

The project aims to remain free to operate. GitHub Actions is used only for lightweight validation until a genuinely free, adequate full-build environment is verified. No paid compute or usage-billed service should be added.
