#!/usr/bin/env python3
"""Проверка, что в репо нет файлов больше лимита (по умолчанию 1 MiB)."""

from __future__ import annotations

import pathlib
import sys


LIMIT_BYTES = 1 * 1024 * 1024  # 1 MiB


def main() -> int:
    root = pathlib.Path(__file__).resolve().parent.parent
    too_big: list[tuple[pathlib.Path, int]] = []

    for path in root.rglob("*"):
        if not path.is_file() or ".git" in path.parts:
            continue
        size = path.stat().st_size
        if size > LIMIT_BYTES:
            too_big.append((path.relative_to(root), size))

    if too_big:
        print(f"Files exceeding {LIMIT_BYTES / (1024 * 1024):.1f} MiB:")
        for path, size in too_big:
            mib = size / (1024 * 1024)
            print(f"  {path} ({mib:.2f} MiB)")
        return 1

    print(f"All files within {LIMIT_BYTES / (1024 * 1024):.1f} MiB limit.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
