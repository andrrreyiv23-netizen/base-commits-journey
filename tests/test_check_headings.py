import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

import sys

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import check_headings as h  # noqa: E402


class TestCheckHeadings(unittest.TestCase):
    def test_clean(self):
        with TemporaryDirectory() as tmp:
            p = Path(tmp) / "doc.md"
            p.write_text("# Title\n\n## Sub\n\n### Sub-sub\n")
            self.assertEqual(h.check(p), [])

    def test_starts_with_h2(self):
        with TemporaryDirectory() as tmp:
            p = Path(tmp) / "doc.md"
            p.write_text("## Wrong start\n")
            issues = h.check(p)
            self.assertTrue(any("should start with H1" in i for i in issues))

    def test_skipped_level(self):
        with TemporaryDirectory() as tmp:
            p = Path(tmp) / "doc.md"
            p.write_text("# Title\n\n### Skipped H2\n")
            issues = h.check(p)
            self.assertTrue(any("level skipped" in i for i in issues))

    def test_two_h1s(self):
        with TemporaryDirectory() as tmp:
            p = Path(tmp) / "doc.md"
            p.write_text("# One\n\n# Two\n")
            issues = h.check(p)
            self.assertTrue(any("H1 headings" in i for i in issues))

    def test_ignores_fenced_code(self):
        with TemporaryDirectory() as tmp:
            p = Path(tmp) / "doc.md"
            p.write_text("# Title\n\n```bash\n# this is a comment\n# another\n```\n")
            self.assertEqual(h.check(p), [])


if __name__ == "__main__":
    unittest.main()
