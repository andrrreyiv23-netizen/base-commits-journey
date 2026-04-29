# Git hooks

Git умеет запускать скрипты до/после ключевых событий: коммит, push, merge.

## Где живут хуки

`.git/hooks/` — локальная папка, **не коммитится**. Чтобы делиться хуками — храни их в репо (`hooks/`) и устанавливай через `pre-commit` или симлинками.

## Самые полезные

| Хук              | Когда срабатывает                              | Зачем                            |
|------------------|-----------------------------------------------|----------------------------------|
| `pre-commit`     | Перед каждым `git commit`                     | Линтеры, формат, тесты           |
| `commit-msg`     | После того, как ты ввёл сообщение             | Проверка формата сообщения       |
| `pre-push`       | Перед каждым `git push`                       | Тяжёлые проверки (тесты, build)  |
| `post-merge`     | После `git pull` / `git merge`                | Перезапуск зависимостей          |

## Минимальный pre-commit

```bash
#!/bin/bash
# .git/hooks/pre-commit

set -e
python3 scripts/check_links.py
python3 scripts/check_markdown_hygiene.py 2>/dev/null || true
```

```bash
chmod +x .git/hooks/pre-commit
```

## pre-commit framework

Лучше использовать [pre-commit.com](https://pre-commit.com/) — он управляет хуками декларативно и работает кросс-платформенно.

```yaml
# .pre-commit-config.yaml
repos:
  - repo: https://github.com/pre-commit/pre-commit-hooks
    rev: v4.6.0
    hooks:
      - id: end-of-file-fixer
      - id: trailing-whitespace
      - id: check-yaml
      - id: check-added-large-files
        args: ["--maxkb=1024"]

  - repo: local
    hooks:
      - id: link-check
        name: Markdown link check
        entry: python3 scripts/check_links.py
        language: system
        pass_filenames: false
```

Установка:

```bash
pip install pre-commit
pre-commit install
pre-commit run --all-files   # прогнать сразу по всему репо
```

## Когда хук падает

```
trailing-whitespace.....................................Failed
```

Скорее всего, хук **сам поправил** файл. Делай `git add` и `git commit` снова.

## Bypass

```bash
git commit --no-verify -m "..."
```

Используй редко. Если хук блокирует — лучше понять, почему.
