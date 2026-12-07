# Roadmap

## Milestone 0 — Repository foundation
- [x] Create public GitHub repository.
- [x] Add project scope, architecture, build constraints and compatibility checklist.
- [x] Add lightweight CI validation.
- [ ] Confirm Actions workflow passes.

## Milestone 1 — Upstream audit
- [ ] Identify the canonical Nothing OS 5.0 community port for `pong`.
- [ ] Verify maintainer identity and canonical source repositories.
- [ ] Determine whether complete buildable source is available.
- [ ] Record license and redistribution permissions.
- [ ] Verify firmware/vendor prerequisites, installation guide and known bugs.
- [ ] Decide whether to use source-based fork, patch set, or binary reference only.

## Milestone 2 — Reproducible source baseline
- [ ] Pin manifest and all source revisions.
- [ ] Audit device tree, kernel, vendor configuration and proprietary dependencies.
- [ ] Document blob extraction and build environment.
- [ ] Reproduce upstream build only if adequate free compute is verified.

## Milestone 3 — Project changes
- [ ] Create subsystem-specific patches.
- [ ] Validate each change independently.
- [ ] Maintain upstream attribution and third-party notices.
- [ ] Avoid redistributing proprietary components without permission.

## Milestone 4 — Device validation
- [ ] Boot and setup tests on physical Phone (2).
- [ ] Complete hardware and telephony checklist.
- [ ] Battery, thermal, stability and recovery tests.
- [ ] Document unsupported features and known issues.

## Milestone 5 — Release
- [ ] Reproducible build provenance.
- [ ] Integrity checksums and release notes.
- [ ] Verified installation and rollback instructions.
- [ ] Clearly identify experimental versus stable status.

## Constraints

The project aims to remain free to operate. GitHub Actions is used only for lightweight validation until a genuinely free, adequate full-build environment is verified. No paid compute or usage-billed service should be added.