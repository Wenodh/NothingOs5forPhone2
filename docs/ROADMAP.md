# Roadmap

## Milestone 0 — Repository foundation
- [x] Create public GitHub repository.
- [x] Add project scope, architecture, build constraints and compatibility checklist.
- [x] Add lightweight CI validation.
- [ ] Confirm Actions workflow passes.

## Milestone 1 — Upstream audit (in progress)
- [x] Identify a publicly reported Nothing OS 5.0 community port for `pong`: NothingExtended R1.0 / R1.0.1.
- [x] Record reported system and vendor bases plus known compatibility caveats.
- [ ] Confirm the canonical developer download and support channels directly.
- [ ] Obtain and verify the maintainer's source repositories, if available.
- [ ] Determine whether complete buildable source is available.
- [ ] Verify license and redistribution permissions for source, patches and binaries.
- [ ] Verify exact R1.0.1 changelog, installation guide, firmware prerequisites and rollback path.
- [ ] Collect independent Phone (2) user reports, especially India UPI/banking, NFC payments, VoLTE, Wi-Fi Calling, camera, Glyph, proximity and battery.
- [ ] Decide whether to use a source-based fork, maintain a patch set, or treat the upstream ROM as a binary reference only.

## Milestone 2 — Reproducible source baseline
- [ ] Pin manifest and all source revisions.
- [ ] Audit device tree, kernel, vendor configuration and proprietary dependencies.
- [ ] Document blob extraction and build environment.
- [ ] Reproduce upstream build only if adequate free compute and legal source access are verified.

## Milestone 3 — Project changes
- [ ] Create subsystem-specific patches only after the baseline is reproducible.
- [ ] Validate each change independently.
- [ ] Maintain upstream attribution and third-party notices.
- [ ] Avoid redistributing proprietary components without permission.

## Milestone 4 — Device validation
- [ ] Boot and setup tests on physical Phone (2).
- [ ] Complete hardware and telephony checklist.
- [ ] Test India-specific UPI and banking applications without promising Play Integrity compatibility.
- [ ] Battery, thermal, stability and recovery tests.
- [ ] Document unsupported features and known issues.

## Milestone 5 — Release
- [ ] Reproducible build provenance.
- [ ] Integrity checksums and release notes.
- [ ] Verified installation and rollback instructions.
- [ ] Clearly identify experimental versus stable status.

## Constraints

The project aims to remain free to operate. GitHub Actions is used only for lightweight validation until a genuinely free, adequate full-build environment is verified. No paid compute or usage-billed service should be added.
