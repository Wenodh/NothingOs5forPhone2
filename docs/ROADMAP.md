# Roadmap

## Milestone 0 — Repository foundation
- [x] Create public GitHub repository.
- [x] Add project scope, architecture, build constraints and compatibility checklist.
- [x] Add lightweight CI validation.
- [ ] Confirm Actions workflow passes.

## Milestone 1 — Upstream verification (in progress)
- [x] Identify the NothingExtended Phone (2) / `pong` first-party project page.
- [x] Record its declared Android 17 / Nothing OS 5.0 target and Nothing OS 4.1 B4.1 vendor/kernel base.
- [x] Compare first-party download-page state with secondary reporting of R1.0.1.
- [x] Identify Nothing's public Phone (2) kernel/device-tree repository and inspect its license and release notes.
- [ ] Verify whether the NothingExtended install package and OTA are currently downloadable, and obtain hashes/signatures.
- [ ] Obtain maintainer confirmation of the canonical source repositories, manifest and build instructions.
- [ ] Verify whether complete system, device, kernel and vendor source is available and buildable.
- [ ] Verify licenses and redistribution permissions for every adopted component.
- [ ] Verify current release changelog, security patch level, exact firmware prerequisites and rollback path.
- [ ] Collect independent Phone (2) reports, especially India UPI/banking, NFC, VoLTE, Wi-Fi Calling, camera, Glyph, proximity, encryption and battery.
- [ ] Decide: source-based fork, project-owned patch set on a lawful AOSP baseline, or binary-only reference.

## Milestone 2 — Reproducible source baseline
- [ ] Select the baseline only after Milestone 1 gates pass.
- [ ] Pin manifest, device tree, kernel and all source revisions.
- [ ] Audit proprietary dependencies and blob extraction provenance.
- [ ] Document the build environment and build commands.
- [ ] Reproduce a clean baseline build using verified free compute.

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
