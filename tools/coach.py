#!/usr/bin/env python3
"""coach — маленький CLI-помощник для journey-репо.

Подсказывает, что коммитить дальше, считает прогресс, показывает темп.

Команды:
    next        — список ближайших задач из ROADMAP/JOURNEY_PLAN
    progress    — текущий счёт коммитов и сколько до цели (100)
    today       — что коммитили сегодня
    help        — эта справка
"""

from __future__ import annotations

import datetime
import pathlib
import re
import subprocess
import sys


ROOT = pathlib.Path(__file__).resolve().parent.parent
TARGET = 100


def cmd_progress() -> int:
    try:
        out = subprocess.check_output(
            ["git", "rev-list", "--count", "HEAD"],
            cwd=ROOT,
            stderr=subprocess.DEVNULL,
        ).decode().strip()
        n = int(out)
    except Exception:
        print("Не удалось посчитать коммиты (git недоступен?)")
        return 1

    print(f"Коммитов на этой ветке: {n}")
    if n >= TARGET:
        print(f"Цель {TARGET} достигнута! 🎉")
    else:
        print(f"До {TARGET}: ещё {TARGET - n} коммитов")
        if n:
            pct = 100 * n / TARGET
            print(f"Прогресс: {pct:.0f}%")
    return 0


def cmd_today() -> int:
    today = datetime.date.today().isoformat()
    try:
        out = subprocess.check_output(
            ["git", "log", "--since", f"{today} 00:00", "--pretty=format:%h %s"],
            cwd=ROOT,
        ).decode().strip()
    except Exception:
        print("Не удалось получить лог")
        return 1

    if not out:
        print(f"Сегодня ({today}) ни одного коммита.")
        return 0

    lines = out.splitlines()
    print(f"Сегодня ({today}): {len(lines)} коммитов")
    for line in lines:
        print(f"  {line}")
    return 0


def cmd_next() -> int:
    plan = ROOT / "JOURNEY_PLAN.md"
    if not plan.exists():
        print("JOURNEY_PLAN.md не найден")
        return 1
    text = plan.read_text(encoding="utf-8")
    todo = re.findall(r"- \[ \] (.+)", text)
    if not todo:
        print("В JOURNEY_PLAN.md не осталось открытых задач 🎉")
        return 0
    print(f"Открытых задач: {len(todo)}. Ближайшие 5:")
    for line in todo[:5]:
        print(f"  • {line}")
    return 0


def cmd_help() -> int:
    print(__doc__)
    return 0


def main(argv: list[str]) -> int:
    cmd = argv[1] if len(argv) > 1 else "help"
    handlers = {
        "progress": cmd_progress,
        "today": cmd_today,
        "next": cmd_next,
        "help": cmd_help,
    }
    handler = handlers.get(cmd)
    if not handler:
        print(f"Неизвестная команда: {cmd}")
        cmd_help()
        return 2
    return handler()


if __name__ == "__main__":
    sys.exit(main(sys.argv))
