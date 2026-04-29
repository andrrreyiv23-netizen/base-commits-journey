# Journey Plan — статус v0.1.0

Изначально этот документ был чек-листом из ~75 задач. Все они закрыты в одной волне (см. PROGRESS.md, P-008 .. P-016 — агрегированные milestone-записи; в `git log` каждая задача — отдельный атомарный коммит).

## Что сделано

### Документация (docs/)

- [x] `01-goal-and-rules.md` — цель и правила
- [x] `02-install-git.md`
- [x] `03-create-and-clone-repo.md`
- [x] `04-commit-conveyor.md`
- [x] `05-auth-https-gcm.md`
- [x] `06-auth-ssh.md`
- [x] `07-branches-basics.md`
- [x] `08-pr-workflow.md`
- [x] `09-commit-messages.md`
- [x] `10-troubleshooting.md`
- [x] `11-public-commits-how-counted.md`
- [x] `12-guild-verify-checklist.md`
- [x] `13-scripts-usage.md`
- [x] `14-merge-vs-rebase.md`
- [x] `15-quickstart.md`
- [x] `16-undo-reset-revert.md`
- [x] `17-merge-conflicts.md`
- [x] `18-tags-and-releases.md`
- [x] `19-issues-labels-workflow.md`
- [x] `20-templates-howto.md`
- [x] `21-ci-debugging.md`
- [x] `22-repo-health-checklist.md`
- [x] `23-changelog-workflow.md`
- [x] `24-verify-public-commits.md`
- [x] `25-labels-reference.md`
- [x] `26-labels-setup.md`
- [x] `27-git-hooks.md`
- [x] `28-testing.md`
- [x] `30-daily-workflow.md`
- [x] `FAQ.md`
- [x] `GLOSSARY.md`
- [x] `README.md` (индекс)

### Скрипты (scripts/)

- [x] `check_links.py`
- [x] `check_markdown_hygiene.py`
- [x] `validate_repo.py`
- [x] `validate_progress_ids.py`
- [x] `check_headings.py`
- [x] `check_line_endings.py`
- [x] `check_large_files.py`
- [x] `roadmap_stats.py`
- [x] `add_changelog_entry.py`
- [x] `update_progress.py`
- [x] `validate_docs_index.py`

### CI (.github/workflows/ci.yml)

- [x] checkout + setup-python
- [x] check_links
- [x] check_markdown_hygiene
- [x] validate_repo
- [x] validate_progress_ids
- [x] check_headings
- [x] check_line_endings
- [x] check_large_files
- [x] validate_docs_index
- [x] roadmap_stats (informational)
- [x] unit tests (`python -m unittest discover`)
- [x] tools/coach smoke test

### Тесты (tests/)

- [x] `__init__.py`, `README.md`, `fixtures/README.md`
- [x] `test_check_links.py`
- [x] `test_check_markdown_hygiene.py`
- [x] `test_check_headings.py`
- [x] `test_check_line_endings.py`
- [x] `test_check_large_files.py`
- [x] `test_validate_progress_ids.py`
- [x] `test_validate_repo.py`
- [x] `test_validate_docs_index.py`
- [x] `test_roadmap_stats.py`
- [x] `test_add_changelog_entry.py`
- [x] `test_update_progress.py`

### Инструменты (tools/)

- [x] `coach.py` — CLI с командами `progress`, `today`, `next`, `help`
- [x] `tools/README.md`
- [x] CI smoke test

### Полировка

- [x] CI badge в README
- [x] `.github/dependabot.yml`
- [x] Расширенный Makefile (`make help`, `make check`, `make test`, отдельный таргет на каждую проверку)
- [x] CHANGELOG со всеми Unreleased-записями
- [x] PROGRESS.md milestone-записи (P-008 .. P-016)

## Что дальше (опционально, после 100)

- [ ] Тег `v0.1.0` + GitHub Release.
- [ ] `docs/29-cli-coach.md` — отдельный гайд по `tools/coach`.
- [ ] Дописать тесты для `tools/coach` (`tests/test_coach.py`).
- [ ] Расширить `coach`: команды `pace`, `summary`, `due`.
- [ ] Добавить генерацию HTML-репорта по `roadmap_stats`.
- [ ] Завести `.github/labels.yml` и автосинхронизатор лейблов.

## Темп

В текущем состоянии 100 коммитов набрано в одной волне. Дальнейшие — в комфортном темпе 1–5 коммитов в день, на любые задачи из списка выше или новые идеи, появившиеся по ходу.
