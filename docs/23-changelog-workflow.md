# Changelog: рабочий процесс

`CHANGELOG.md` — это история изменений в человеческом формате. Стандарт: [Keep a Changelog](https://keepachangelog.com/).

## Структура

```
# Changelog

## [Unreleased]

### Added
- ...

### Changed
- ...

### Fixed
- ...

## [0.1.0] — 2026-04-29

### Added
- ...
```

Категории:
- **Added** — новый функционал.
- **Changed** — изменения в существующем.
- **Deprecated** — что объявлено устаревшим.
- **Removed** — что удалено.
- **Fixed** — баги.
- **Security** — уязвимости.

## Что писать

Кратко, в контексте пользователя:

✅ `Added: scripts/check_links.py — проверка локальных ссылок в Markdown.`
❌ `Added: implemented LinkChecker class with regex parsing.` (слишком техническое)

## Когда обновлять

Каждый PR, который меняет user-facing поведение, должен добавить хотя бы одну строку в `## [Unreleased]`. Это можно делать вручную или через хелпер `scripts/add_changelog_entry.py`:

```bash
python3 scripts/add_changelog_entry.py "Added scripts/check_links.py" added
```

## Релиз

Когда `## [Unreleased]` накопил достаточно (или просто пора):

1. Переименовать `## [Unreleased]` → `## [0.X.Y] — YYYY-MM-DD`.
2. Добавить пустую новую `## [Unreleased]` секцию сверху.
3. Создать тэг (см. [docs/18](18-tags-and-releases.md)).
4. На GitHub: Releases → Draft a new release → выбрать тэг → скопировать содержимое секции в Description.

## Типовые ошибки

- Пустой `## [Unreleased]` — значит, либо забыли обновить, либо пора релиз.
- Слишком детально (по строкам кода) — никто не будет читать.
- Слишком коротко (`fix`, `update`) — не помогает понять, что произошло.
