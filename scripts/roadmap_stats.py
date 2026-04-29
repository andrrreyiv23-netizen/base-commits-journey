#!/usr/bin/env python3
"""Статистика по этапам ROADMAP.md и закрытым задачам в PROGRESS.md."""

from __future__ import annotations

import pathlib
import re
import sys


STAGE_RE = re.compile(r"^##\s+(Этап\s+\d+.*)$")
DONE_RE = re.compile(r"\| ✅ Done\s*\|")
ID_RE = re.compile(r"\| (P-\d{3}) \|")


def main() -> int:
    root = pathlib.Path(__file__).resolve().parent.parent
    roadmap = root / "ROADMAP.md"
    progress = root / "PROGRESS.md"

    stages: list[str] = []
    if roadmap.exists():
        for line in roadmap.read_text(encoding="utf-8").splitlines():
            m = STAGE_RE.match(line)
            if m:
                stages.append(m.group(1))

    progress_text = progress.read_text(encoding="utf-8") if progress.exists() else ""
    total_ids = ID_RE.findall(progress_text)
    done_lines = DONE_RE.findall(progress_text)

    print("Roadmap stages:")
    for s in stages:
        print(f"  - {s}")

    print()
    print("Progress:")
    print(f"  Total tasks tracked: {len(total_ids)}")
    print(f"  Done:                {len(done_lines)}")
    if total_ids:
        pct = 100 * len(done_lines) / len(total_ids)
        print(f"  Completion:          {pct:.1f}%")

    return 0


if __name__ == "__main__":
    sys.exit(main())
