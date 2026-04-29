#!/usr/bin/env python3
"""Проверка уникальности и формата ID в PROGRESS.md.

ID должен соответствовать `P-NNN`, где NNN — три цифры.
Дубли запрещены.
"""

from __future__ import annotations

import pathlib
import re
import sys


ID_RE = re.compile(r"\| (P-\d{3}) \|")


def main() -> int:
    root = pathlib.Path(__file__).resolve().parent.parent
    progress = root / "PROGRESS.md"

    if not progress.exists():
        print("PROGRESS.md not found")
        return 1

    text = progress.read_text(encoding="utf-8")
    ids = ID_RE.findall(text)

    if not ids:
        print("PROGRESS.md contains no IDs (P-NNN). Add at least one row.")
        return 1

    seen: dict[str, int] = {}
    duplicates: list[str] = []

    for pid in ids:
        seen[pid] = seen.get(pid, 0) + 1

    for pid, count in seen.items():
        if count > 1:
            duplicates.append(f"{pid} appears {count} times")

    if duplicates:
        print("Duplicate IDs in PROGRESS.md:")
        for d in duplicates:
            print(f"  {d}")
        return 1

    print(f"PROGRESS.md OK: {len(ids)} unique IDs.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
