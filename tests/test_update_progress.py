import unittest

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import update_progress as up  # noqa: E402


class TestUpdateProgress(unittest.TestCase):
    def test_row_re_matches_done(self):
        line = "| P-001 | 2026-04-29 | Title | Acceptance | files | ✅ Done       |"
        m = up.ROW_RE.match(line)
        self.assertIsNotNone(m)
        assert m is not None
        self.assertEqual(m.group(2), "✅ Done")

    def test_row_re_matches_in_progress(self):
        line = "| P-002 | 2026-04-29 | Title | Acceptance | files | 🟡 In progress |"
        m = up.ROW_RE.match(line)
        self.assertIsNotNone(m)
        assert m is not None
        self.assertEqual(m.group(2), "🟡 In progress")

    def test_row_re_skips_format_example(self):
        # Format example has P-NNN, not a real row
        line = "| P-NNN | YYYY-MM-DD | Краткий заголовок | Что | path/to/file | ✅ Done |"
        m = up.ROW_RE.match(line)
        self.assertIsNone(m)


if __name__ == "__main__":
    unittest.main()
