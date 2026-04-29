#!/usr/bin/env python3
"""Проверка, что текстовые файлы используют LF (а не CRLF)."""

from __future__ import annotations

import pathlib
import sys


TEXT_EXTENSIONS = {".md", ".py", ".yml", ".yaml", ".json", ".sh", ".txt", ".ini", ".cfg", ".toml"}


def find_text_files(root: pathlib.Path) -> list[pathlib.Path]:
    out: list[pathlib.Path] = []
    for p in root.rglob("*"):
        if p.is_file() and ".git" not in p.parts and p.suffix.lower() in TEXT_EXTENSIONS:
            out.append(p)
    return out


def has_crlf(path: pathlib.Path) -> bool:
    raw = path.read_bytes()
    return b"\r\n" in raw


def main() -> int:
    root = pathlib.Path(__file__).resolve().parent.parent
    bad: list[pathlib.Path] = []

    for path in find_text_files(root):
        if has_crlf(path):
            bad.append(path.relative_to(root))

    if bad:
        print("Files with CRLF line endings (should be LF):")
        for p in bad:
            print(f"  {p}")
        return 1

    print("All text files use LF.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
