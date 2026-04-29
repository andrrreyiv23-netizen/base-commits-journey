#!/usr/bin/env python3
"""Простой проверщик локальных ссылок в Markdown-файлах.

Бежит по всем `*.md` в репозитории и проверяет, что относительные ссылки
вида `[text](path/to/file.md)` указывают на существующие файлы.

Внешние ссылки (http/https/mailto) не проверяются — для этого нужен сетевой
запрос, и это работа отдельного скрипта.

Возвращает код 1, если найдены битые ссылки.
"""

from __future__ import annotations

import pathlib
import re
import sys


LINK_RE = re.compile(r"\[[^\]]*\]\(([^)]+)\)")
EXTERNAL_PREFIXES = ("http://", "https://", "mailto:", "tel:", "#")

# Относительные GitHub-маршруты вида `../../issues`, `../../pulls` и т.п.
# не являются локальными файлами и должны проверяться отдельным скриптом.
GITHUB_RELATIVE_ROUTES = (
    "../../issues",
    "../../pulls",
    "../../actions",
    "../../wiki",
    "../../releases",
    "../../security",
)


def find_markdown_files(root: pathlib.Path) -> list[pathlib.Path]:
    return [p for p in root.rglob("*.md") if ".git" not in p.parts]


def extract_links(md_path: pathlib.Path) -> list[str]:
    text = md_path.read_text(encoding="utf-8")
    return LINK_RE.findall(text)


def is_external_or_anchor(link: str) -> bool:
    """True для http/https/mailto/tel/# и для GitHub-маршрутов."""
    if link.startswith(EXTERNAL_PREFIXES):
        return True
    if link.startswith(GITHUB_RELATIVE_ROUTES):
        return True
    return False


def resolve(md_path: pathlib.Path, link: str) -> pathlib.Path:
    target = link.split("#", 1)[0].split("?", 1)[0]
    return (md_path.parent / target).resolve()


def collect_broken(root: pathlib.Path) -> list[str]:
    broken: list[str] = []
    for md in find_markdown_files(root):
        for link in extract_links(md):
            if is_external_or_anchor(link) or not link.strip():
                continue
            target = resolve(md, link)
            if not target.exists():
                rel = md.relative_to(root) if md.is_relative_to(root) else md
                broken.append(f"{rel}: {link}")
    return broken


def main() -> int:
    root = pathlib.Path(__file__).resolve().parent.parent
    broken = collect_broken(root)

    if broken:
        print("Broken local links:")
        for line in broken:
            print(f"  {line}")
        return 1

    print("All local Markdown links OK.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
