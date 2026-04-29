# Changelog

Все заметные изменения проекта будут попадать сюда.

Формат — [Keep a Changelog](https://keepachangelog.com/ru/1.1.0/), версии — [SemVer](https://semver.org/lang/ru/).

## [Unreleased]

### Added

- LICENSE (MIT), `.gitignore`, `.editorconfig`, `.gitattributes` — базовая гигиена.
- README, ROADMAP, PROGRESS, CHANGELOG — каркас навигации и трекинга.
- CONTRIBUTING, CODE_OF_CONDUCT, SECURITY, SUPPORT — community-файлы.
- `docs/` — 25 гайдов по Git/GitHub/CI/Guild с индексом в `docs/README.md`.
- `docs/FAQ.md`, `docs/GLOSSARY.md` — справочники.
- `.github/ISSUE_TEMPLATE/{bug_report,feature_request}.md` — шаблоны issue.
- `.github/pull_request_template.md` — шаблон PR.
- `.github/CODEOWNERS` — автоматический ревьюер.
- `.github/workflows/ci.yml` — CI с 9 проверками + тесты + smoke test.
- `.github/dependabot.yml` — еженедельные обновления GitHub Actions.
- `scripts/check_links.py` — проверка локальных ссылок в Markdown.
- `scripts/check_markdown_hygiene.py` — trailing whitespace, final newline, табы.
- `scripts/validate_repo.py` — наличие ключевых файлов.
- `scripts/validate_progress_ids.py` — уникальность ID в PROGRESS.md.
- `scripts/check_headings.py` — иерархия Markdown-заголовков.
- `scripts/check_line_endings.py` — LF only.
- `scripts/check_large_files.py` — лимит 1 MiB.
- `scripts/roadmap_stats.py` — статистика по этапам.
- `scripts/add_changelog_entry.py` — хелпер для CHANGELOG.
- `scripts/update_progress.py` — подсветка in-progress задач.
- `scripts/validate_docs_index.py` — синхронность `docs/README.md` и файлов.
- `tests/` — юнит-тесты для всех скриптов (`unittest`, ~40 тестов).
- `tools/coach.py` — CLI-помощник: `progress`, `today`, `next`, `help`.
- `Makefile` — таргеты для каждой проверки и `make check` для всего сразу.
- CI badge в README.
