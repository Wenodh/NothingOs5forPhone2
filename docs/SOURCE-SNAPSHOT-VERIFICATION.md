# Source snapshot verification

This project uses the community [LineageOS 24.0 / Android 17 Phone (2) snapshot](https://github.com/Szmazwidi/android_device_nothing_Pong/tree/lineage-24.0) as a **candidate for independent evaluation**, not as a verified build baseline or a Nothing OS 5.0 source port.

## What this validator checks

`scripts/validate_source_snapshot.py` is an offline, standard-library-only metadata validator. It can check:

- XML parsing and `<project>` entries in a resolved repo manifest;
- immutable 40-character commit SHA revisions;
- duplicate project names/paths and unsafe project paths;
- an optional device overlay manifest;
- patch-series JSON structure, unique projects/patch names, patch file presence and SHA-256;
- safe relative file paths and before/after SHA-256 metadata.

It does **not** download or sync repositories, verify that remote Git objects remain available, validate Git signatures, inspect the semantic safety of patches, execute the upstream patch helper, apply patches, validate proprietary blob rights, or prove that a ROM builds or boots. A successful metadata check is not a build result.

## Obtain the inputs

Use the upstream repository's documented source snapshot and retain its original provenance. The relevant upstream files are:

- [Full resolved manifest](https://github.com/Szmazwidi/android_device_nothing_Pong/blob/lineage-24.0/manifests/pong-a17-full-known-good.xml)
- [Pinned Phone (2) overlay](https://github.com/Szmazwidi/android_device_nothing_Pong/blob/lineage-24.0/manifests/pong-a17-known-good.xml)
- [Patch series and patches directory](https://github.com/Szmazwidi/android_device_nothing_Pong/tree/lineage-24.0/manifests/patches)
- [Snapshot notes](https://github.com/Szmazwidi/android_device_nothing_Pong/blob/lineage-24.0/manifests/README.md)

Keep the full manifest, overlay, `series.json` and patch files in a separate local audit directory. Do not copy vendor blobs, firmware, ROM ZIPs, signing keys or other proprietary payloads into this repository.

## Run the offline checks

From this repository root (adjust paths to your local audit directory):

```bash
python3 scripts/validate_source_snapshot.py \
  --manifest ../pong-a17-audit/pong-a17-full-known-good.xml \
  --expected-projects 1245 \
  --overlay ../pong-a17-audit/pong-a17-known-good.xml \
  --series ../pong-a17-audit/patches/series.json \
  --patch-dir ../pong-a17-audit/patches \
  --expected-patches 13

python3 -m unittest discover -s scripts/tests -v
```

The expected counts above reflect the upstream snapshot as documented at audit time. If upstream changes the snapshot, review the diff and update the expected values deliberately rather than weakening the checks.

## Safe next steps after metadata validation

1. Review the manifest's remotes, project overrides, copyfile/linkfile entries and every pinned source revision.
2. Confirm all 1,245 Git objects and required Git LFS objects can actually be fetched; a syntactically pinned SHA does not guarantee availability.
3. Review all patch content and the checksum-aware upstream helper. Run the helper's read-only `--check` only in a disposable, fully synced checkout after reviewing it.
4. Review SELinux policy changes, the localized Settings resource edits and Dolby line-ending churn with subsystem owners.
5. Establish lawful proprietary dependency extraction/provisioning and matching firmware requirements.
6. Only then consider a clean build on a verified, genuinely free host with adequate resources. The published notes recommend approximately 64 GB RAM and 400 GB free disk.

Do not run the separate Pong-Development setup script as-is; its destructive directory cleanup, mutable branch clones and remote script execution were identified in the source audit. Do not flash any output as part of metadata validation.
