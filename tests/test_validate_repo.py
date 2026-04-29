import unittest
from pathlib import Path

import sys

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import validate_repo as vr  # noqa: E402


class TestValidateRepo(unittest.TestCase):
    def test_required_files_list_includes_readme(self):
        self.assertIn("README.md", vr.REQUIRED_FILES)

    def test_required_files_list_includes_license(self):
        self.assertIn("LICENSE", vr.REQUIRED_FILES)

    def test_required_files_list_includes_changelog(self):
        self.assertIn("CHANGELOG.md", vr.REQUIRED_FILES)

    def test_actual_repo_has_all_required(self):
        for rel in vr.REQUIRED_FILES:
            self.assertTrue((ROOT / rel).exists(), f"missing: {rel}")


if __name__ == "__main__":
    unittest.main()
