# Base Commits Journey

[![CI](https://github.com/andrrreyiv23-netizen/base-commits-journey/actions/workflows/ci.yml/badge.svg)](https://github.com/andrrreyiv23-netizen/base-commits-journey/actions/workflows/ci.yml)

Личный путь к 100 публичным коммитам на default-ветке для верификации в [Base Guild](https://guild.xyz/base).

Принцип простой: каждый коммит — это маленький, осмысленный шаг (документация, скрипт, чек-лист, шаблон, CI). Без накрутки, без пустых коммитов, без backdate.

## Что внутри

| Каталог / файл       | Зачем                                                     |
|----------------------|-----------------------------------------------------------|
| [`docs/`](docs/)     | Гайды по Git, GitHub, рабочим процессам                   |
| [`scripts/`](scripts/) | Утилиты (Python stdlib): валидация, проверки, статистика |
| [`tests/`](tests/)   | Юнит-тесты к `scripts/` (`unittest`)                      |
| [`tools/`](tools/)   | CLI: `coach.py` — прогресс/темп/что коммитить дальше      |
| [`.github/`](.github/) | CI workflows, шаблоны issue/PR, CODEOWNERS              |
| `ROADMAP.md`         | Этапы и задачи (план до 100 коммитов)                     |
| `PROGRESS.md`        | Mini-issue трекер (одна задача — одна строка)             |
| `CHANGELOG.md`       | Краткая история заметных изменений                        |

## Как пользоваться

1. Открыть [`ROADMAP.md`](ROADMAP.md) — выбрать ближайшую задачу.
2. Завести строку в [`PROGRESS.md`](PROGRESS.md) с ID и acceptance criteria.
3. Сделать изменения, закоммитить с понятным сообщением (см. [docs/09-commit-messages.md](docs/09-commit-messages.md)).
4. `git push` — коммит становится публичным и попадает в счётчик контрибьюций.

## Правила (без накрутки)

- Атомарные коммиты — одна мысль на коммит.
- Никаких `--allow-empty`, никаких backdate, никаких массовых «fix typo» по 50 файлам.
- Каждый коммит должен содержать осмысленную полезную работу — даже маленькую.

Подробнее в [docs/01-goal-and-rules.md](docs/01-goal-and-rules.md).

## Лицензия

[MIT](LICENSE).
