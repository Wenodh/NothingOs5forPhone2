# Roadmap

## Milestone 0 — Repository foundation
- [x] Create public GitHub repository.
- [x] Add project scope, architecture, build constraints and compatibility checklist.
- [x] Add lightweight CI validation.
- [x] Confirm documentation and project validation workflow passes.

## Milestone 1 — Upstream and source verification (in progress)
- [x] Identify the NothingExtended Phone (2) / pong first-party project page.
- [x] Record its declared Android 17 / Nothing OS 5.0 target and Nothing OS 4.1 B4.1 vendor/kernel base.
- [x] Compare first-party download-page state with secondary reporting of R1.0.1.
- [x] Identify Nothing's public Phone (2) kernel/device-tree repository and inspect its license and release notes.
- [x] Identify the Android 17 / LineageOS 24.0 Phone (2) community bring-up.
- [x] Pin the audited community source snapshot to immutable commit `3e84d58862728242c8802d785df6c21eec414ed8`.
- [x] Inspect the full manifest structure: 1,245 project entries, pinned 40-character revisions and unique checkout paths.
- [x] Audit both HTTPS remotes, the default branch, 23 linkfiles, one copyfile, and overlay replacement metadata; validate safe paths and unique destinations.
- [x] Compare all nine device-overlay entries against the full manifest by checkout path, repository name and revision.
- [x] Identify the 13-project / 101-file patch bundle and its checksum-aware apply helper.
- [x] Fix validator behavior to permit repeated repository names at distinct checkout paths, as valid repo manifests allow.
- [x] Add tests for repeated project names, duplicate paths, overlay revision mismatch, patch path traversal, unknown remotes, unsafe linkfile destinations and duplicate link destinations.
- [x] Add a pinned-upstream CI verifier that downloads only manifest/JSON/patch text into a temporary directory; no repo sync or script execution.
- [x] Confirm pinned-upstream CI passes: 1,245 projects, nine matching overlay entries, 13 patch SHA-256 values and 101 file-state records (480,820 bytes fetched).
- [x] Confirm the Android 17 / LineageOS 24.0 device tree is explicitly unofficial and not listed in the official Phone (2) supported build branches.
- [x] Identify the separate Pong-Development Android 17 device/vendor/kernel source repositories.
- [x] Inspect the Pong-Development setup script and record unsafe/non-reproducible behavior; do not run it as-is.
- [x] Perform initial static-content review of all 13 patch files and the snapshot helper; no obvious embedded shell execution, network fetch or credential material found in the patch files.
- [x] Review the seven SELinux entries against AOSP compatibility semantics; keep final type-mapping/compatibility test as a build gate.
- [x] Statically review the Settings resource change and Dolby patch; record the backup-label wording regression and line-ending-only Dolby churn.
- [x] Apply all 13 patches in disposable changed-file snapshots and verify all 101 before/after SHA-256 states; no full Android source checkout was modified.
- [ ] Verify all 1,245 pinned Git objects and required Git LFS payloads; current automated spot-check covers nine device projects and 13 patch targets.
- [x] Verify 18 exact GitHub commit objects across device and patch targets, following permanent redirects (including Dolby).
- [x] Verify all three AOSP Gitiles patch-target commits; 21 unique device/patch-target commit objects now resolve exactly.
- [x] Inspect all six vendor Git LFS pointers and confirm the LFS batch API advertises download actions; 436,562,944 payload bytes were not downloaded.
- [ ] Audit proprietary ArcSoft/Morpho blob provenance and usage/redistribution terms; LFS availability is not a license grant.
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

## Milestone 3 — Nothing OS experience and integration
- [ ] Establish a lawful source/porting path for genuine Nothing OS 5.0 system components.
- [ ] Identify compatible Nothing-specific apps, services, launcher, fonts, wallpapers and UI resources.
- [ ] Implement only source-backed and legally redistributable integrations.
- [ ] Clearly distinguish genuine Nothing components from recreated visual/behavioral equivalents.
- [ ] Validate each integration without degrading Phone (2) hardware support.

## Milestone 4 — Physical device validation
- [ ] Boot and setup tests on physical Phone (2).
- [ ] Test calls, SMS, data, VoLTE and Wi-Fi Calling on relevant Indian carriers.
- [ ] Test NFC and UPI/banking apps; document Play Integrity behavior without bypass promises.
- [ ] Test camera, microphone, speakers, Bluetooth, Glyph, sensors, GPS, Wi-Fi, hotspot and charging.
- [ ] Test encryption, OTA, battery, thermal behavior, stability and recovery.
- [ ] Document unsupported features and known issues.

## Milestone 5 — Release
- [ ] Reproducible build provenance.
- [ ] Security and compatibility review.
- [ ] Integrity checksums and release notes.
- [ ] Verified installation and rollback documentation.
- [ ] Final physical-device validation.
- [ ] Clearly identify experimental versus stable status.

## Constraints

The project aims to remain free to operate. GitHub Actions is used only for lightweight validation and small metadata downloads; it is not used for a full Android source sync/build. No paid compute, paid APIs, paid storage or usage-billed services should be introduced.
