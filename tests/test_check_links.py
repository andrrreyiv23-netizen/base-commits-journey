import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

import sys

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import check_links  # noqa: E402


class TestCheckLinks(unittest.TestCase):
    def test_skips_external(self):
        self.assertTrue(check_links.is_external_or_anchor("https://example.com"))
        self.assertTrue(check_links.is_external_or_anchor("http://example.com"))
        self.assertTrue(check_links.is_external_or_anchor("mailto:foo@bar"))
        self.assertTrue(check_links.is_external_or_anchor("tel:+123"))
        self.assertTrue(check_links.is_external_or_anchor("#anchor"))

    def test_skips_github_relative_routes(self):
        self.assertTrue(check_links.is_external_or_anchor("../../issues"))
        self.assertTrue(check_links.is_external_or_anchor("../../pulls"))

    def test_keeps_local_links(self):
        self.assertFalse(check_links.is_external_or_anchor("docs/foo.md"))
        self.assertFalse(check_links.is_external_or_anchor("./README.md"))
        self.assertFalse(check_links.is_external_or_anchor("../README.md"))

    def test_finds_broken_link(self):
        with TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            (tmp_path / "doc.md").write_text("[bad](does_not_exist.md)\n")
            broken = check_links.collect_broken(tmp_path)
            self.assertEqual(len(broken), 1)
            self.assertIn("does_not_exist.md", broken[0])

    def test_no_broken_when_target_exists(self):
        with TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            (tmp_path / "target.md").write_text("# T\n")
            (tmp_path / "doc.md").write_text("[ok](target.md)\n")
            broken = check_links.collect_broken(tmp_path)
            self.assertEqual(broken, [])


if __name__ == "__main__":
    unittest.main()
