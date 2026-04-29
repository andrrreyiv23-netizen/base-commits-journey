import re
import unittest

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import validate_progress_ids as v  # noqa: E402


class TestValidateProgressIds(unittest.TestCase):
    def test_id_pattern_matches_proper_id(self):
        self.assertTrue(v.ID_RE.search("| P-001 | foo |"))
        self.assertTrue(v.ID_RE.search("| P-123 | bar |"))

    def test_id_pattern_rejects_garbage(self):
        self.assertFalse(v.ID_RE.search("| 001 | foo |"))
        self.assertFalse(v.ID_RE.search("| P-1 | foo |"))
        self.assertFalse(v.ID_RE.search("| P-NNN | foo |"))

    def test_finds_all_in_text(self):
        text = "| P-001 |\n| P-002 |\n| P-003 |"
        self.assertEqual(v.ID_RE.findall(text), ["P-001", "P-002", "P-003"])

    def test_detects_duplicates(self):
        ids = ["P-001", "P-002", "P-001"]
        seen: dict[str, int] = {}
        for pid in ids:
            seen[pid] = seen.get(pid, 0) + 1
        dups = [k for k, c in seen.items() if c > 1]
        self.assertEqual(dups, ["P-001"])


if __name__ == "__main__":
    unittest.main()
