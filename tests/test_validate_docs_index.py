import unittest
from pathlib import Path

import sys

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import validate_docs_index as v  # noqa: E402


class TestValidateDocsIndex(unittest.TestCase):
    def test_link_re_matches_simple(self):
        self.assertEqual(
            v.LINK_RE.findall("[01](01-foo.md)"),
            ["01-foo.md"],
        )

    def test_link_re_skips_non_md(self):
        self.assertEqual(v.LINK_RE.findall("[external](https://x.com)"), [])

    def test_link_re_extracts_multiple(self):
        text = "[a](a.md) and [b](b.md)"
        self.assertEqual(v.LINK_RE.findall(text), ["a.md", "b.md"])


if __name__ == "__main__":
    unittest.main()
