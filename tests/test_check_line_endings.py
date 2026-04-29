import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

import sys

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import check_line_endings as cle  # noqa: E402


class TestCheckLineEndings(unittest.TestCase):
    def test_lf_is_ok(self):
        with TemporaryDirectory() as tmp:
            p = Path(tmp) / "doc.md"
            p.write_bytes(b"line one\nline two\n")
            self.assertFalse(cle.has_crlf(p))

    def test_crlf_is_bad(self):
        with TemporaryDirectory() as tmp:
            p = Path(tmp) / "doc.md"
            p.write_bytes(b"line one\r\nline two\r\n")
            self.assertTrue(cle.has_crlf(p))

    def test_mixed_crlf(self):
        with TemporaryDirectory() as tmp:
            p = Path(tmp) / "doc.md"
            p.write_bytes(b"line one\nline two\r\n")
            self.assertTrue(cle.has_crlf(p))


if __name__ == "__main__":
    unittest.main()
