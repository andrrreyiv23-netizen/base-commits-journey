#!/usr/bin/env python3
"""Хелпер: добавить запись в секцию `## [Unreleased]` файла CHANGELOG.md.

Использование:

    python3 scripts/add_changelog_entry.py "Added scripts/check_links.py" added

Категории: added, changed, deprecated, removed, fixed, security.
"""

from __future__ import annotations

import pathlib
import sys


CATEGORIES = {
    "added": "Added",
    "changed": "Changed",
    "deprecated": "Deprecated",
    "removed": "Removed",
    "fixed": "Fixed",
    "security": "Security",
}


def main(argv: list[str]) -> int:
    if len(argv) != 3:
        print(__doc__)
        return 2

    message = argv[1].strip()
    category = argv[2].lower().strip()

    if category not in CATEGORIES:
        print(f"Unknown category: {category}. Choose one of: {', '.join(CATEGORIES)}")
        return 2

    section_name = CATEGORIES[category]
    root = pathlib.Path(__file__).resolve().parent.parent
    changelog = root / "CHANGELOG.md"

    if not changelog.exists():
        print("CHANGELOG.md not found")
        return 1

    text = changelog.read_text(encoding="utf-8")
    if "## [Unreleased]" not in text:
        print("CHANGELOG.md has no `## [Unreleased]` section")
        return 1

    section_marker = f"### {section_name}"
    new_line = f"- {message}"

    if section_marker in text:
        # Вставить под последний bullet существующей секции
        before, _, after = text.partition(section_marker)
        # Найти первую строку, которая не bullet — туда и вставим
        lines = after.splitlines(keepends=True)
        insert_at = 1  # сразу после заголовка секции
        for i, line in enumerate(lines[1:], start=1):
            if line.startswith("- ") or line.strip() == "":
                insert_at = i + 1
            else:
                break
        lines.insert(insert_at, f"{new_line}\n")
        text = before + section_marker + "".join(lines)
    else:
        # Создать секцию под `## [Unreleased]`
        marker = "## [Unreleased]"
        before, _, after = text.partition(marker)
        text = (
            before
            + marker
            + "\n\n"
            + section_marker
            + "\n"
            + new_line
            + "\n"
            + after.lstrip("\n")
        )

    changelog.write_text(text, encoding="utf-8")
    print(f"Added to CHANGELOG.md under {section_marker}: {message}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
