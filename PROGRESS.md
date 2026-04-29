# Mini-Issue Tracker (Progress)

Каждая строка — одна закрытая задача. Перед коммитом строка добавляется со статусом `🟡 In progress`, после коммита переводится в `✅ Done` и заполняется поле `Files changed`.

## Формат

| ID    | Date       | Title                          | Acceptance criteria                       | Files changed     | Status        |
|-------|------------|--------------------------------|-------------------------------------------|-------------------|---------------|
| P-NNN | YYYY-MM-DD | Краткий заголовок задачи       | 1) Что сделано. 2) Где это видно.         | path/to/file.md   | ✅ Done       |

## Текущий журнал

| ID    | Date       | Title                                          | Acceptance criteria                                                                | Files changed                                                              | Status   |
|-------|------------|------------------------------------------------|------------------------------------------------------------------------------------|----------------------------------------------------------------------------|----------|
| P-001 | 2026-04-29 | chore: add MIT license                         | 1) Файл `LICENSE` с MIT.                                                           | LICENSE                                                                    | ✅ Done  |
| P-002 | 2026-04-29 | chore: add .gitignore                          | 1) Игнор Python/Node/IDE/секретов.                                                 | .gitignore                                                                 | ✅ Done  |
| P-003 | 2026-04-29 | chore: add .editorconfig                       | 1) charset utf-8, lf, insert_final_newline.                                         | .editorconfig                                                              | ✅ Done  |
| P-004 | 2026-04-29 | chore: add .gitattributes                      | 1) Нормализация LF, бинарные форматы помечены.                                      | .gitattributes                                                             | ✅ Done  |
| P-005 | 2026-04-29 | docs: add README                               | 1) Цель, что внутри, как пользоваться, ссылка на правила.                          | README.md                                                                  | ✅ Done  |
| P-006 | 2026-04-29 | docs: add ROADMAP                              | 1) 5 этапов с разбивкой по коммитам.                                               | ROADMAP.md                                                                 | ✅ Done  |
| P-007 | 2026-04-29 | docs: add PROGRESS tracker                     | 1) Таблица + формат записи.                                                         | PROGRESS.md                                                                | ✅ Done  |
| P-008 | 2026-04-29 | feat: documentation suite (docs/02-30, FAQ, GLOSSARY) | 1) 25+ гайдов по Git, GitHub, CI, Guild. 2) Индекс в docs/README.md.        | docs/                                                                      | ✅ Done  |
| P-009 | 2026-04-29 | feat: scripts suite                            | 1) 10 проверочных Python-скриптов на stdlib. 2) Каждый возвращает не-0 при ошибках. | scripts/                                                                   | ✅ Done  |
| P-010 | 2026-04-29 | ci: 9-step workflow                            | 1) check_links + 8 других проверок + tests + coach smoke test.                      | .github/workflows/ci.yml                                                   | ✅ Done  |
| P-011 | 2026-04-29 | test: unit tests for all scripts               | 1) 10 файлов в tests/, ~40 тестов. 2) `python3 -m unittest discover` зелёный.       | tests/                                                                     | ✅ Done  |
| P-012 | 2026-04-29 | feat: tools/coach CLI                          | 1) Команды progress/today/next/help. 2) Без зависимостей. 3) В CI smoke test.       | tools/coach.py, tools/README.md                                            | ✅ Done  |
| P-013 | 2026-04-29 | chore: dependabot for github-actions           | 1) Еженедельные PR на обновление actions.                                            | .github/dependabot.yml                                                     | ✅ Done  |
| P-014 | 2026-04-29 | chore: extended Makefile                       | 1) Таргет на каждую проверку + test + check.                                         | Makefile                                                                   | ✅ Done  |
| P-015 | 2026-04-29 | docs: CI badge in README                       | 1) Badge со ссылкой на actions.                                                      | README.md                                                                  | ✅ Done  |
| P-016 | 2026-04-29 | docs: comprehensive CHANGELOG                  | 1) Все добавления перечислены в Unreleased.                                          | CHANGELOG.md                                                               | ✅ Done  |
