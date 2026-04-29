# Как пользоваться шаблонами

В `.github/` лежат заготовки, которые GitHub подставляет автоматически.

## Issue templates

Файлы в `.github/ISSUE_TEMPLATE/`:

- `bug_report.md` — для багов.
- `feature_request.md` — для идей.
- `config.yml` (опционально) — управляет, какие шаблоны показывать и с какими лейблами.

При нажатии **New issue** GitHub покажет диалог выбора шаблона.

## PR template

Один файл: `.github/pull_request_template.md`. Применяется ко всем PR.

GitHub поддерживает множественные PR-шаблоны через `?template=name.md` в URL формы создания PR — но это для продвинутых случаев.

## CODEOWNERS

`.github/CODEOWNERS` назначает автоматических ревьюеров по путям:

```
*                     @andrrreyiv23-netizen
docs/                 @andrrreyiv23-netizen
.github/workflows/    @andrrreyiv23-netizen
```

Когда кто-то откроет PR, в который попадает один из этих путей, GitHub сразу запросит ревью у указанных пользователей.

## Dependabot

`.github/dependabot.yml`:

```yaml
version: 2
updates:
  - package-ecosystem: "github-actions"
    directory: "/"
    schedule:
      interval: "weekly"
```

Будет открывать PR с обновлениями GitHub Actions раз в неделю.

## Workflows

`.github/workflows/<name>.yml`. См. [docs/21-ci-debugging.md](21-ci-debugging.md).

## Совет

Не делай шаблоны слишком длинными. Если PR-template на 30 пунктов — никто не будет читать. 5–7 пунктов чек-листа достаточно.
