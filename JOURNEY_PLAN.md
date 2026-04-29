# Journey Plan — оставшиеся ~76 коммитов

Этот документ — живой план, по которому ты сам(а) добиваешь репозиторий до 100 коммитов. Не часть «product»-доков, можешь удалить позже или переименовать в `docs/00-journey-plan.md`.

Стартовый каркас (24 коммита) уже на месте: см. `git log`.

## Темп

- Реалистичный темп — 5–10 коммитов в день. Тогда 76 оставшихся коммитов = ~10–15 дней.
- Не нужно делать всё за один заход — Guild смотрит публичный счётчик, ему всё равно растянулось это на неделю или две.

## Правила (повтор из README)

- Один коммит = одна осмысленная правка.
- Перед коммитом — добавь строку в `PROGRESS.md`. После коммита — переведи статус в `✅ Done`.
- Никаких пустых коммитов, backdate, спама.

## Чек-лист задач (бери сверху вниз)

### Документация Git/GitHub (≈ 25 коммитов)

- [ ] `docs/02-install-git.md` — установка Git на macOS / Windows / Linux.
- [ ] `docs/03-create-and-clone-repo.md` — `git init`, `git clone`, удалённый origin.
- [ ] `docs/04-commit-conveyor.md` — `git status` / `git add` / `git diff --cached` / `git commit`.
- [ ] `docs/05-auth-https-gcm.md` — HTTPS-аутентификация через Git Credential Manager.
- [ ] `docs/06-auth-ssh.md` — генерация ed25519 ключа, добавление в GitHub.
- [ ] `docs/07-branches-basics.md` — ветки, переключение, мердж.
- [ ] `docs/08-pr-workflow.md` — fork → branch → PR → review → merge.
- [ ] `docs/10-troubleshooting.md` — типовые проблемы и их решения.
- [ ] `docs/11-public-commits-how-counted.md` — как GitHub считает контрибьюции.
- [ ] `docs/12-guild-verify-checklist.md` — чек-лист перед нажатием Verify в Guild.
- [ ] `docs/13-scripts-usage.md` — как запускать каждый скрипт из `scripts/`.
- [ ] `docs/14-merge-vs-rebase.md` — отличия, когда что использовать.
- [ ] `docs/16-undo-reset-revert.md` — `git reset` vs `git revert` vs `git restore`.
- [ ] `docs/17-merge-conflicts.md` — как решать конфликты.
- [ ] `docs/18-tags-and-releases.md` — `git tag`, GitHub Releases.
- [ ] `docs/19-issues-labels-workflow.md` — issues, лейблы, milestones.
- [ ] `docs/20-templates-howto.md` — как пользоваться шаблонами в репо.
- [ ] `docs/21-ci-debugging.md` — что делать, если CI красный.
- [ ] `docs/22-repo-health-checklist.md` — что проверять раз в неделю.
- [ ] `docs/23-changelog-workflow.md` — как обновлять `CHANGELOG.md`.
- [ ] `docs/24-verify-public-commits.md` — как проверить, что коммит публичный.
- [ ] `docs/25-labels-reference.md` — список используемых лейблов.
- [ ] `docs/26-labels-setup.md` — как создать лейблы через GitHub UI / API.
- [ ] `docs/27-git-hooks.md` — pre-commit, commit-msg, pre-push.
- [ ] `docs/FAQ.md` + `docs/GLOSSARY.md` — типовые вопросы и термины.

Каждый файл = 1 коммит + ссылка добавляется в `docs/README.md` (часто это будет ещё один коммит).

### Скрипты и проверки (≈ 15 коммитов)

- [ ] `scripts/check_markdown_hygiene.py` — trailing spaces, отсутствующий final newline.
- [ ] `scripts/validate_repo.py` — наличие LICENSE/README/CONTRIBUTING/etc.
- [ ] `scripts/validate_progress_ids.py` — уникальность ID в `PROGRESS.md`.
- [ ] `scripts/check_headings.py` — корректная иерархия `#`/`##`/`###`.
- [ ] `scripts/check_line_endings.py` — все файлы с LF, без CRLF.
- [ ] `scripts/check_large_files.py` — лимит на размер файлов в репо (1 MiB).
- [ ] `scripts/roadmap_stats.py` — сколько задач закрыто на каждом этапе.
- [ ] `scripts/add_changelog_entry.py` — хелпер для добавления записи в `CHANGELOG`.
- [ ] `scripts/update_progress.py` — открыть `PROGRESS.md`, найти последнюю строку, подсветить `🟡 In progress`.
- [ ] `scripts/validate_docs_index.py` — проверяет, что все `docs/*.md` упомянуты в `docs/README.md`.

Для каждого скрипта = минимум 2 коммита: сам скрипт + подключение в CI workflow.

### Тесты (≈ 12 коммитов)

- [ ] `tests/__init__.py` + `tests/README.md` — структура.
- [ ] `tests/fixtures/README.md` — описание фикстур.
- [ ] По одному файлу `tests/test_<script>.py` на каждый скрипт выше (10 штук).

### Инструменты (≈ 5 коммитов)

- [ ] `tools/coach.py` — CLI с командами `--report`, `--next`, `--stats`.
- [ ] `tools/README.md` — документация.
- [ ] `docs/29-cli-coach.md` — как пользоваться CLI.
- [ ] CI: smoke-проверка `python tools/coach.py --help`.
- [ ] README: добавить раздел про tools.

### Полировка (≈ 5 коммитов)

- [ ] CI badge в README.
- [ ] `.github/dependabot.yml` для GitHub Actions.
- [ ] Финальная проверка ссылок (исправить мелочи).
- [ ] Тег `v0.1.0` + запись в `CHANGELOG.md`.
- [ ] README: финальный раздел «Что дальше».

## Как трекать прогресс

- Каждое выполненное задание → строка в `PROGRESS.md` со статусом `✅ Done`.
- Когда счётчик коммитов на главной странице репо достигнет 100 — иди в Guild.xyz/base и нажимай **Verify**.

Удачи. Главное правило: **меньше коммитов в день, но осмысленных** — лучше, чем много пустых.
