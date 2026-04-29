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
