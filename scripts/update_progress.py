#!/usr/bin/env python3
"""Подсветить последние «🟡 In progress» задачи в PROGRESS.md."""

from __future__ import annotations

import pathlib
import re
import sys


ROW_RE = re.compile(r"^\|\s*(P-\d{3})\s*\|.*\|\s*(🟡 In progress|✅ Done|⏸ Paused)\s*\|")


def main() -> int:
    root = pathlib.Path(__file__).resolve().parent.parent
    progress = root / "PROGRESS.md"

    if not progress.exists():
        print("PROGRESS.md not found")
        return 1

    in_progress: list[str] = []
    done = 0
    paused = 0

    for line in progress.read_text(encoding="utf-8").splitlines():
        m = ROW_RE.match(line)
        if not m:
            continue
        pid, status = m.group(1), m.group(2)
        if status == "🟡 In progress":
            in_progress.append(f"  {pid}: {line.strip()}")
        elif status == "✅ Done":
            done += 1
        elif status == "⏸ Paused":
            paused += 1

    print(f"Done:        {done}")
    print(f"Paused:      {paused}")
    print(f"In progress: {len(in_progress)}")
    if in_progress:
        print()
        print("In-progress tasks:")
        for line in in_progress:
            print(line)
        print()
        print("Tip: close them by setting status to ✅ Done before opening new ones.")

    return 0


if __name__ == "__main__":
    sys.exit(main())
