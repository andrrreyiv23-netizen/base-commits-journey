import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

import sys

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import check_markdown_hygiene as h  # noqa: E402


class TestMarkdownHygiene(unittest.TestCase):
    def test_clean_file(self):
        with TemporaryDirectory() as tmp:
            p = Path(tmp) / "doc.md"
            p.write_text("# Title\n\nClean content.\n")
            self.assertEqual(h.check_file(p), [])

    def test_trailing_whitespace(self):
        with TemporaryDirectory() as tmp:
            p = Path(tmp) / "doc.md"
            p.write_text("# Title\n\nLine with space   \n")
            issues = h.check_file(p)
            self.assertTrue(any("trailing whitespace" in i for i in issues))

    def test_missing_final_newline(self):
        with TemporaryDirectory() as tmp:
            p = Path(tmp) / "doc.md"
            p.write_text("# Title\n\nNo final NL")
            issues = h.check_file(p)
            self.assertIn("missing final newline", issues)

    def test_tab_character(self):
        with TemporaryDirectory() as tmp:
            p = Path(tmp) / "doc.md"
            p.write_text("# Title\n\nLine\twith\ttab\n")
            issues = h.check_file(p)
            self.assertTrue(any("tab character" in i for i in issues))


if __name__ == "__main__":
    unittest.main()
