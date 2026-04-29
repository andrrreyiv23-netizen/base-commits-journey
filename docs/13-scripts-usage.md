# Использование скриптов

Все скрипты лежат в `scripts/` и написаны на Python stdlib (без зависимостей).

## Запуск

```bash
python3 scripts/<name>.py
```

Возвращают `0`, если всё ок, и не-`0`, если что-то нашли.

## Список

### `check_links.py`

Проверяет относительные ссылки в Markdown. Внешние (http/https/mailto) и GitHub-маршруты (`../../issues`) — пропускает.

```bash
python3 scripts/check_links.py
```

### `check_markdown_hygiene.py`

Trailing whitespace, отсутствующий final newline, табы в Markdown.

```bash
python3 scripts/check_markdown_hygiene.py
```

### `validate_repo.py`

Проверяет наличие ключевых файлов: README, LICENSE, CONTRIBUTING, CODE_OF_CONDUCT и т.п.

### `validate_progress_ids.py`

В `PROGRESS.md` ID должны быть уникальны. Скрипт ищет дубли.

### `check_headings.py`

Проверяет иерархию заголовков: `#` → `##` → `###` без пропусков уровней.

### `check_line_endings.py`

Все текстовые файлы должны быть с LF (не CRLF).

### `check_large_files.py`

Файлы в репо не должны превышать 1 MiB (без LFS).

### `roadmap_stats.py`

Считает закрытые задачи по этапам.

### `add_changelog_entry.py`

Хелпер для добавления записи в `CHANGELOG.md` под `## [Unreleased]`.

```bash
python3 scripts/add_changelog_entry.py "docs: add new guide" added
```

### `update_progress.py`

Открывает `PROGRESS.md`, ищет последнюю строку с `🟡 In progress` и подсвечивает.

## Запуск всего сразу

```bash
make check
```

Эквивалент: запустить все scripts/* один за другим, упасть на первом ненулевом коде.
