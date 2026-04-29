# Roadmap

План движения от 0 до 100 коммитов. Каждый блок — это набор атомарных коммитов, каждый из которых вносит реальное изменение.

## Этап 1. Фундамент репозитория (≈ коммиты 1–18)

- LICENSE, .gitignore, .editorconfig, .gitattributes.
- README, ROADMAP, PROGRESS, CHANGELOG.
- CONTRIBUTING, CODE_OF_CONDUCT, SECURITY, SUPPORT.
- docs/ — оглавление, цели и правила, quickstart, стиль коммитов.
- .github/ — issue templates (bug, feature), PR template, CODEOWNERS.
- CI: базовый workflow, который запускается на push/PR.

## Этап 2. Документация Git/GitHub (≈ коммиты 19–45)

- Установка Git, базовая настройка, аутентификация (HTTPS / SSH).
- Создание и клонирование репозитория, ветки, merge vs rebase.
- Commit conveyor: атомарные коммиты, история, правка последнего коммита.
- PR-процесс, review, merge, защита веток.
- Как считаются публичные коммиты, чек-лист верификации Guild.
- Шаблоны issue/PR, лейблы, milestones.
- FAQ, глоссарий.

## Этап 3. Скрипты и автоматизация (≈ коммиты 46–75)

- `scripts/check_links.py` — проверка ссылок в Markdown.
- `scripts/check_markdown_hygiene.py` — trailing spaces, finальный newline.
- `scripts/validate_repo.py` — наличие ключевых файлов.
- `scripts/validate_progress_ids.py` — уникальность ID в PROGRESS.md.
- `scripts/check_headings.py` — иерархия заголовков.
- `scripts/check_line_endings.py` — нормализация LF.
- `scripts/check_large_files.py` — лимит на размер файлов.
- `scripts/roadmap_stats.py` — счётчик задач по этапам.
- Подключить каждый скрипт в CI отдельным шагом.

## Этап 4. Тесты и CLI (≈ коммиты 76–95)

- `tests/` — каркас на `unittest`, фикстуры.
- Юнит-тесты на каждый скрипт из `scripts/`.
- `tools/coach.py` — CLI с командами `--report`, `--next`, `--stats`.
- Документация по тестам и CLI.
- CI: запуск тестов и smoke-проверка CLI.

## Этап 5. Полировка (≈ коммиты 96–100)

- Бейдж CI в README.
- Dependabot.
- Финальная проверка ссылок, гигиены, line endings.
- Мини-релиз `v0.1.0` с тегом и записью в CHANGELOG.

## Темп

2–5 коммитов в день — комфортно. Главное — атомарность, а не количество. Один осмысленный коммит лучше десяти «fix typo».
