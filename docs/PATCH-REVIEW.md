# Android 17 patch review

**Review scope:** static review of the 13 patch files in the immutable source snapshot `3e84d58862728242c8802d785df6c21eec414ed8`. The static review did not compile Android, run tests from upstream, or validate behavior on a device. A separate CI preflight later applied the patches only to disposable snapshots containing the exact changed base files.

## Commit and patch integrity

The pinned-upstream workflow verifies the SHA-256 digest of all 13 patch files, all 101 file-state records, and that each patch target's revision exactly matches the corresponding project in the 1,245-entry full manifest.

The separate commit-object workflow verifies that the 18 GitHub-hosted device/patch project commits resolve to the exact pinned SHA. It follows GitHub's permanent redirects, including the `Pong-Development/hardware_dolby` repository redirect. Three AOSP projects use `android.googlesource.com`; the workflow now checks these through Gitiles separately. Check the workflow result before treating those three as verified.

A commit API response proves that the requested commit object is addressable through that host. It does not prove a complete clone, availability of all reachable objects, LFS payload access, or that a clean `repo sync` will succeed.

## Patch-by-patch findings

### 1. `system/sepolicy` — seven compatibility-ignore symbols

The patch adds `device_extras`, `glyph_app`, `nt_chg_recovery`, `proc_charger`, `proc_simulated_temp`, `sltntc`, and `sysfs_powershare` to `private/compat/202504/202504.ignore.cil`.

This is a versioned SELinux compatibility-ignore file, not an `allow` rule and not a request to set SELinux permissive. Android's policy-compatibility documentation explains that an ignore entry records that a new platform type has no matching type in an older vendor-policy version. The entries therefore need to be checked against the Android 17 public/private type definitions and the vendor policy version used by Phone (2). The compatibility test must pass without hiding a real type mapping requirement.

References: [AOSP SELinux policy compatibility](https://source.android.com/docs/security/features/selinux/compatibility) and [AOSP SELinux policy build](https://source.android.com/docs/security/features/selinux/build).

**Finding:** plausible compatibility metadata, but the seven names still need type-definition and compatibility-test evidence before acceptance. Do not describe this patch as a runtime security-policy relaxation.

### 2. `vendor/lineage` — Settings backup label across 86 locales

The patch changes `config_backup_settings_label` from `@string/backup_transport_setting_label` to `@string/privacy_settings_title` in 85 locale overlays and the default resource (86 files total).

The replacement is a valid-looking Settings resource reference, but its displayed meaning changes: a backup entry may now be labelled “Privacy” rather than “Backup”. This may be a build-compatibility workaround, but it is not a semantically equivalent label. The correct replacement should be confirmed against the Android 17 Settings resource catalog and the intended Settings screen. Preserve a translated backup-specific label if the original resource is unavailable.

**Finding:** likely user-facing wording regression; needs resource/build and UI verification. No automatic change to the upstream patch was made.

### 3. `hardware/dolby` — line-ending churn

The patch rewrites a 768-line Kotlin file from CRLF to LF. Comparing the old and new file bodies after normalizing line endings shows only one semantic difference: a trailing comma added after a list element. The GitHub avatar-fetching code and external GitHub URLs are present in the pre-patch file too; this patch does not introduce those network requests.

**Finding:** the patch appears behavior-neutral apart from the trailing comma, but the large line-ending-only diff obscures review. A future upstream cleanup should submit a minimal normalized diff. The source commit is now resolved by the redirect-aware GitHub commit check.

### 4. `build/make` — product package removals

The patch removes conditional inclusion of `com.android.ranging` and removes `vendor_tracing_descriptors` from the base vendor package list.

**Finding:** these removals may be required for the candidate build, but could remove ranging functionality or vendor tracing support. Check the Phone (2) product configuration and dependencies before accepting them.

### 5. `hardware/interfaces` — Android 17 FCM 6 matrix

The patch adds `framework_compatibility_matrix.6.android17.xml`, registers it in the Android 17 matrix list and declares radio/ISap/radio-config HIDL requirements.

**Finding:** the matrix is plausible as an Android 17 FCM compatibility addition, but its radio versions and instances must be compared with the actual Phone (2) device manifest and vendor HALs. A successful build alone is not sufficient; VINTF compatibility must be checked.

### 6. `build/soong` — optional recovery config lookup

The patch changes direct access to `RecoveryDefaultTouchRotation` into `config.get(...)`, allowing the property to be absent without a key lookup failure.

**Finding:** a narrow null-safe compatibility fix. Confirm that the default behavior when the key is absent matches the recovery build's intended default.

### 7. `frameworks/native` — input dispatcher test signature

The patch updates the fake input-dispatcher policy test implementation to accept the additional key-code parameter.

**Finding:** test-only API signature synchronization; compile the affected inputflinger tests in a complete source tree.

### 8. `hardware/lineage/compat` — audio library dependency

The patch adds `libaudiobase` to a shared library's dependencies.

**Finding:** plausible dependency declaration; verify that the target module is available to the vendor partition and that no dependency/linker issue is introduced.

### 9. `lineage-sdk` — Settings constant compatibility

The patch replaces two Settings constant references with their literal setting keys and updates a comment.

**Finding:** this avoids compile-time dependency on constants not exposed by the selected platform API. Verify the literal keys against Android 17 Settings provider behavior and run the database upgrade path tests; this code migrates persisted settings.

### 10. `packages/apps/LineageParts` — backlight seek-bar hook

The patch removes `@Override` from `updateTouchProgress`, with a comment that Android 17 no longer exposes the hook as overridable.

**Finding:** source may compile, but the method may no longer be called by the superclass. The custom backlight timeout progress behavior could therefore be lost. Verify the interaction on-device or replace it with a supported hook.

### 11–13. XMP Toolkit, Google Highway and Skia

The patches add `vendor_available: true` to `zuid_md5`, `xmp_toolkit_sdk`, `libhwy` and `libskia_skcms`.

**Finding:** these declarations permit vendor-side dependency use. Verify module dependency closure, VNDK/vendor interface constraints and licensing for the actual linked libraries.

## Disposable patch application preflight

The CI workflow [49151329762](https://github.com/Wenodh/NothingOs5forPhone2/actions/runs/49151329762) completed a read-only source-file preflight for all 13 patches:

- Downloaded only the 101 file paths listed in the pinned patch index, from their exact manifest commit revisions.
- Verified every existing base file against its recorded `before` SHA-256.
- Confirmed the new-file paths were absent before patching.
- Ran `git apply --check` and applied each patch only inside a temporary directory containing those changed files.
- Verified every resulting file against its recorded `after` SHA-256.
- Fetched 446,240 bytes of source-file content for the preflight.

All 13 patch applications and all 101 before/after file-state checks passed. No full Git repository was cloned, no patch was applied to an Android source checkout, no upstream script was executed, and no build or device test was run. This validates patch mechanics and the snapshot's file hashes; it does not validate compilation, runtime behavior, security policy outcomes or license rights.

## Review outcome

- No patch file contained an obvious embedded shell command, remote script execution, credential, or destructive filesystem command during static inspection.
- The SELinux compatibility entries require mapping/test evidence; they are not runtime allow rules.
- The Settings backup label substitution is a likely user-facing wording regression.
- The Dolby patch's semantic delta is only a trailing comma; its line-ending churn is unnecessary noise.
- The LineageParts hook may no longer be invoked after removing the override annotation.
- FCM/VINTF, package-removal, vendor dependency and settings-migration changes require a complete source build and focused tests.

Do not apply these patches to a live device tree or produce a flashable artifact based on this static review alone. The next safe step is a disposable, fully synced checkout with verified commit/LFS inputs, followed by a read-only patch preflight and targeted build/tests.
