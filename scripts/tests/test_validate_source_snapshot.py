import hashlib
import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from validate_source_snapshot import (
    ValidationError,
    read_manifest,
    read_patch_series,
    validate_overlay_subset,
    validate_patch_series_manifest,
)


class SourceSnapshotValidationTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)

    def tearDown(self):
        self.temp.cleanup()

    def test_manifest_requires_unique_paths_and_pinned_revisions(self):
        manifest = self.root / "manifest.xml"
        manifest.write_text(
            '<manifest><project name="platform/a" path="a" revision="' + "a" * 40 + '"/></manifest>',
            encoding="utf-8",
        )
        self.assertEqual(read_manifest(manifest, 1), 1)

    def test_manifest_allows_same_repository_at_distinct_checkout_paths(self):
        manifest = self.root / "manifest.xml"
        manifest.write_text(
            '<manifest>'
            '<project name="LineageOS/common" path="device/a" revision="' + "a" * 40 + '"/>'
            '<project name="LineageOS/common" path="device/b" revision="' + "b" * 40 + '"/>'
            '</manifest>',
            encoding="utf-8",
        )
        self.assertEqual(read_manifest(manifest, 2), 2)

    def test_manifest_rejects_duplicate_checkout_paths(self):
        manifest = self.root / "manifest.xml"
        manifest.write_text(
            '<manifest>'
            '<project name="platform/a" path="same" revision="' + "a" * 40 + '"/>'
            '<project name="platform/b" path="same" revision="' + "b" * 40 + '"/>'
            '</manifest>',
            encoding="utf-8",
        )
        with self.assertRaises(ValidationError):
            read_manifest(manifest, None)


    def test_manifest_rejects_unknown_remote(self):
        manifest = self.root / "manifest.xml"
        manifest.write_text(
            '<manifest><remote name="known" fetch="https://github.com/"/>'
            '<project name="owner/repo" path="repo" remote="missing" revision="' + "a" * 40 + '"/>'
            '</manifest>',
            encoding="utf-8",
        )
        with self.assertRaises(ValidationError):
            read_manifest(manifest, None)

    def test_manifest_rejects_unsafe_linkfile_destination(self):
        manifest = self.root / "manifest.xml"
        manifest.write_text(
            '<manifest><remote name="github" fetch="https://github.com/"/>'
            '<default remote="github"/>'
            '<project name="owner/repo" path="repo" revision="' + "a" * 40 + '">'
            '<linkfile src="safe.txt" dest="../outside"/></project></manifest>',
            encoding="utf-8",
        )
        with self.assertRaises(ValidationError):
            read_manifest(manifest, None)

    def test_manifest_rejects_duplicate_linkfile_destinations(self):
        manifest = self.root / "manifest.xml"
        manifest.write_text(
            '<manifest><remote name="github" fetch="https://github.com/"/>'
            '<default remote="github"/>'
            '<project name="owner/repo" path="repo" revision="' + "a" * 40 + '">'
            '<linkfile src="one" dest="same"/><copyfile src="two" dest="same"/>'
            '</project></manifest>',
            encoding="utf-8",
        )
        with self.assertRaises(ValidationError):
            read_manifest(manifest, None)

    def test_manifest_rejects_branch_names(self):
        manifest = self.root / "manifest.xml"
        manifest.write_text(
            '<manifest><project name="platform/a" revision="lineage-24.0"/></manifest>',
            encoding="utf-8",
        )
        with self.assertRaises(ValidationError):
            read_manifest(manifest, None)

    def test_overlay_must_match_full_manifest_revision(self):
        full = self.root / "full.xml"
        overlay = self.root / "overlay.xml"
        full.write_text(
            '<manifest><project name="device/tree" path="device/tree" revision="' + "a" * 40 + '"/></manifest>',
            encoding="utf-8",
        )
        overlay.write_text(
            '<manifest><project name="device/tree" path="device/tree" revision="' + "b" * 40 + '"/></manifest>',
            encoding="utf-8",
        )
        with self.assertRaises(ValidationError):
            validate_overlay_subset(full, overlay)


    def test_patch_revisions_must_match_manifest(self):
        manifest = self.root / "manifest.xml"
        manifest.write_text(
            '<manifest><project name="LineageOS/android_build" path="build/make" revision="' + "a" * 40 + '"/></manifest>',
            encoding="utf-8",
        )
        series = self.root / "series.json"
        series.write_text(json.dumps([{
            "project": "build/make",
            "revision": "b" * 40,
            "patch": "change.patch",
            "sha256": "c" * 64,
            "files": [{"path": "a.txt", "before": None, "after": "d" * 64}],
        }]), encoding="utf-8")
        with self.assertRaises(ValidationError):
            validate_patch_series_manifest(series, manifest)

    def test_patch_series_verifies_checksum_and_file_hashes(self):
        patch_dir = self.root / "patches"
        patch_dir.mkdir()
        patch = b"diff --git a/a b/a\n"
        (patch_dir / "change.patch").write_bytes(patch)
        series = self.root / "series.json"
        series.write_text(json.dumps([{
            "project": "build/make",
            "revision": "b" * 40,
            "patch": "change.patch",
            "sha256": hashlib.sha256(patch).hexdigest(),
            "files": [{"path": "a/file.txt", "before": "c" * 64, "after": "d" * 64}],
        }]), encoding="utf-8")
        self.assertEqual(read_patch_series(series, patch_dir, 1), (1, 1))

    def test_patch_series_rejects_path_traversal(self):
        patch_dir = self.root / "patches"
        patch_dir.mkdir()
        patch = b"x"
        (patch_dir / "change.patch").write_bytes(patch)
        series = self.root / "series.json"
        series.write_text(json.dumps([{
            "project": "build/make",
            "revision": "b" * 40,
            "patch": "change.patch",
            "sha256": hashlib.sha256(patch).hexdigest(),
            "files": [{"path": "../outside", "before": None, "after": "d" * 64}],
        }]), encoding="utf-8")
        with self.assertRaises(ValidationError):
            read_patch_series(series, patch_dir, 1)


if __name__ == "__main__":
    unittest.main()
