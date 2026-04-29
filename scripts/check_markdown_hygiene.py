#!/usr/bin/env python3
"""Проверка гигиены Markdown-файлов.

Ловит:
- trailing whitespace (пробелы в конце строк)
- отсутствие финального newline
- табы в Markdown (рекомендуется пробелы)

Возвращает 1, если что-то найдено.
"""

from __future__ import annotations

import pathlib
import sys


def find_markdown_files(root: pathlib.Path) -> list[pathlib.Path]:
    return [p for p in root.rglob("*.md") if ".git" not in p.parts]


def check_file(path: pathlib.Path) -> list[str]:
    text = path.read_text(encoding="utf-8")
    issues: list[str] = []

    if text and not text.endswith("\n"):
        issues.append("missing final newline")

    for i, line in enumerate(text.splitlines(), 1):
        stripped = line.rstrip("\n")
        if stripped != stripped.rstrip():
            issues.append(f"line {i}: trailing whitespace")
        if "\t" in stripped:
            issues.append(f"line {i}: tab character")

    return issues


def main() -> int:
    root = pathlib.Path(__file__).resolve().parent.parent
    failed = False

    for md in find_markdown_files(root):
        issues = check_file(md)
        if issues:
            failed = True
            rel = md.relative_to(root)
            print(f"{rel}:")
            for issue in issues:
                print(f"  {issue}")

    if failed:
        return 1
    print("Markdown hygiene OK.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
