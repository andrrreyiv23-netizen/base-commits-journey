#!/usr/bin/env python3
"""Проверка, что каждый файл `docs/*.md` упомянут в `docs/README.md`."""

from __future__ import annotations

import pathlib
import re
import sys


LINK_RE = re.compile(r"\[[^\]]*\]\(([^)]+\.md)\)")


def main() -> int:
    root = pathlib.Path(__file__).resolve().parent.parent
    docs_dir = root / "docs"
    index = docs_dir / "README.md"

    if not index.exists():
        print("docs/README.md not found")
        return 1

    indexed: set[str] = set()
    for link in LINK_RE.findall(index.read_text(encoding="utf-8")):
        if link.startswith(("http://", "https://", "mailto:", "../")):
            continue
        indexed.add(link)

    actual: set[str] = set()
    for md in docs_dir.glob("*.md"):
        if md.name == "README.md":
            continue
        actual.add(md.name)

    missing = actual - indexed
    extras = indexed - actual

    failed = False

    if missing:
        failed = True
        print("docs/README.md is missing links to:")
        for m in sorted(missing):
            print(f"  {m}")

    if extras:
        failed = True
        print("docs/README.md links to files that don't exist:")
        for e in sorted(extras):
            print(f"  {e}")

    if not failed:
        print(f"docs index OK: {len(actual)} docs, all linked.")

    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
