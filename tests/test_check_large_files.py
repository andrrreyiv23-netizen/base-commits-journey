import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

import sys

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import check_large_files as cl  # noqa: E402


class TestCheckLargeFiles(unittest.TestCase):
    def test_limit_is_one_mib(self):
        self.assertEqual(cl.LIMIT_BYTES, 1 * 1024 * 1024)

    def test_small_file_passes_threshold(self):
        with TemporaryDirectory() as tmp:
            p = Path(tmp) / "tiny.bin"
            p.write_bytes(b"x" * 100)
            self.assertLessEqual(p.stat().st_size, cl.LIMIT_BYTES)

    def test_large_file_exceeds_threshold(self):
        with TemporaryDirectory() as tmp:
            p = Path(tmp) / "big.bin"
            p.write_bytes(b"x" * (cl.LIMIT_BYTES + 1))
            self.assertGreater(p.stat().st_size, cl.LIMIT_BYTES)


if __name__ == "__main__":
    unittest.main()
