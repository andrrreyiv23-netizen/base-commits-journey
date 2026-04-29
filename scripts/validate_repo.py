#!/usr/bin/env python3
"""Проверка наличия ключевых файлов в репозитории."""

from __future__ import annotations

import pathlib
import sys


REQUIRED_FILES = [
    "README.md",
    "LICENSE",
    "CONTRIBUTING.md",
    "CODE_OF_CONDUCT.md",
    "SECURITY.md",
    "SUPPORT.md",
    "CHANGELOG.md",
    "ROADMAP.md",
    "PROGRESS.md",
    ".gitignore",
    ".editorconfig",
    ".gitattributes",
    ".github/pull_request_template.md",
    ".github/CODEOWNERS",
    "docs/README.md",
]


def main() -> int:
    root = pathlib.Path(__file__).resolve().parent.parent
    missing: list[str] = []

    for rel in REQUIRED_FILES:
        if not (root / rel).exists():
            missing.append(rel)

    if missing:
        print("Missing required files:")
        for path in missing:
            print(f"  {path}")
        return 1

    print(f"All {len(REQUIRED_FILES)} required files present.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
