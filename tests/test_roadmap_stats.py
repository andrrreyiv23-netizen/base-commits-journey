import unittest

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import roadmap_stats as rs  # noqa: E402


class TestRoadmapStats(unittest.TestCase):
    def test_stage_re_matches(self):
        m = rs.STAGE_RE.match("## Этап 1. Foundation")
        self.assertIsNotNone(m)
        assert m is not None
        self.assertIn("Этап 1", m.group(1))

    def test_stage_re_skips_h3(self):
        self.assertIsNone(rs.STAGE_RE.match("### Etap 1"))

    def test_id_re_finds_ids(self):
        text = "| P-001 | x |\n| P-002 | y |"
        self.assertEqual(rs.ID_RE.findall(text), ["P-001", "P-002"])

    def test_done_re_matches(self):
        text = "| P-001 | t | a | f | ✅ Done   |"
        self.assertEqual(len(rs.DONE_RE.findall(text)), 1)


if __name__ == "__main__":
    unittest.main()
