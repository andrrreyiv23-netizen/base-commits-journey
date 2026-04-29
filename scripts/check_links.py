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


def is_external(link: str) -> bool:
    return link.startswith(EXTERNAL_PREFIXES)


def resolve(md_path: pathlib.Path, link: str) -> pathlib.Path:
    target = link.split("#", 1)[0].split("?", 1)[0]
    return (md_path.parent / target).resolve()


def main() -> int:
    root = pathlib.Path(__file__).resolve().parent.parent
    broken: list[tuple[pathlib.Path, str]] = []

    for md in find_markdown_files(root):
        for link in extract_links(md):
            if is_external(link) or not link.strip():
                continue
            if link.startswith(GITHUB_RELATIVE_ROUTES):
                continue
            target = resolve(md, link)
            if not target.exists():
                broken.append((md.relative_to(root), link))

    if broken:
        print("Broken local links:")
        for md, link in broken:
            print(f"  {md}: {link}")
        return 1

    print("All local Markdown links OK.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
