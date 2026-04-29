#!/usr/bin/env python3
"""Проверка иерархии заголовков в Markdown.

Правила:
- Каждый файл (кроме шаблонов с YAML front matter) начинается с H1 (`# ...`).
- Не пропускаем уровни (нельзя сразу из H1 в H3).
- В файле не больше одного H1.

Заголовки внутри fenced code blocks (```...```) не учитываются — это часто
комментарии в bash или YAML.
"""

from __future__ import annotations

import pathlib
import re
import sys


HEADING_RE = re.compile(r"^(#{1,6})\s+\S")
FENCE_RE = re.compile(r"^```")


def find_markdown_files(root: pathlib.Path) -> list[pathlib.Path]:
    out: list[pathlib.Path] = []
    for p in root.rglob("*.md"):
        if ".git" in p.parts:
            continue
        # GitHub-шаблоны (.github/) имеют свои конвенции и часто без H1
        if ".github" in p.parts:
            continue
        out.append(p)
    return out


def headings_of(path: pathlib.Path) -> list[tuple[int, int, str]]:
    out: list[tuple[int, int, str]] = []
    in_fence = False
    for i, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if FENCE_RE.match(line):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        match = HEADING_RE.match(line)
        if match:
            level = len(match.group(1))
            out.append((i, level, line.strip()))
    return out


def has_yaml_frontmatter(path: pathlib.Path) -> bool:
    text = path.read_text(encoding="utf-8")
    return text.startswith("---\n") and "\n---\n" in text


def check(path: pathlib.Path) -> list[str]:
    issues: list[str] = []
    headings = headings_of(path)

    if not headings:
        # Файлы без заголовков (шаблоны с YAML front matter) пропускаем
        if has_yaml_frontmatter(path):
            return issues
        issues.append("no headings at all")
        return issues

    if headings[0][1] != 1 and not has_yaml_frontmatter(path):
        issues.append(f"line {headings[0][0]}: file should start with H1, got H{headings[0][1]}")

    h1_count = sum(1 for _, level, _ in headings if level == 1)
    if h1_count > 1:
        issues.append(f"file has {h1_count} H1 headings (only one allowed)")

    prev_level = headings[0][1]
    for line_no, level, text in headings[1:]:
        if level > prev_level + 1:
            issues.append(
                f"line {line_no}: heading level skipped (H{prev_level} -> H{level}): {text!r}"
            )
        prev_level = level

    return issues


def main() -> int:
    root = pathlib.Path(__file__).resolve().parent.parent
    failed = False

    for md in find_markdown_files(root):
        issues = check(md)
        if issues:
            failed = True
            print(f"{md.relative_to(root)}:")
            for issue in issues:
                print(f"  {issue}")

    if failed:
        return 1
    print("All Markdown heading hierarchies OK.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
