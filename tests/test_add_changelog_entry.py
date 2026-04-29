import unittest

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import add_changelog_entry as ace  # noqa: E402


class TestAddChangelogEntry(unittest.TestCase):
    def test_categories_include_added(self):
        self.assertIn("added", ace.CATEGORIES)
        self.assertEqual(ace.CATEGORIES["added"], "Added")

    def test_categories_include_security(self):
        self.assertIn("security", ace.CATEGORIES)

    def test_categories_have_capitalized_values(self):
        for key, val in ace.CATEGORIES.items():
            self.assertTrue(val[0].isupper(), f"{key}: {val} should start with uppercase")


if __name__ == "__main__":
    unittest.main()
