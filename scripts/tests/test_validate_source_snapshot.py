import hashlib
import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from validate_source_snapshot import ValidationError, read_manifest, read_patch_series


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

    def test_manifest_rejects_branch_names(self):
        manifest = self.root / "manifest.xml"
        manifest.write_text(
            '<manifest><project name="platform/a" revision="lineage-24.0"/></manifest>',
            encoding="utf-8",
        )
        with self.assertRaises(ValidationError):
            read_manifest(manifest, None)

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
