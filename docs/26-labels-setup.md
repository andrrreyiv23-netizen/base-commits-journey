# Создание лейблов

Лейблы из [docs/25-labels-reference.md](25-labels-reference.md) можно создавать тремя способами.

## Способ 1. Через UI

Репо → Issues → **Labels** (правый верхний угол) → **New label**.

Долго, если лейблов много, но понятно.

## Способ 2. Через GitHub CLI (`gh`)

```bash
gh label create "bug" --color "d73a4a" --description "Поведение ошибочное"
gh label create "enhancement" --color "a2eeef" --description "Новая фича"
# ...
```

Можно скриптом (`scripts/create_labels.sh`).

## Способ 3. Через API + curl

```bash
TOKEN=ghp_xxx
REPO=andrrreyiv23-netizen/base-commits-journey

curl -s -X POST -H "Authorization: Bearer $TOKEN" \
  -H "Accept: application/vnd.github+json" \
  https://api.github.com/repos/$REPO/labels \
  -d '{"name":"bug","color":"d73a4a","description":"Bug"}'
```

## Удалить лейбл

```bash
curl -s -X DELETE -H "Authorization: Bearer $TOKEN" \
  https://api.github.com/repos/$REPO/labels/old-label
```

## Изменить цвет/описание

```bash
curl -s -X PATCH -H "Authorization: Bearer $TOKEN" \
  -H "Accept: application/vnd.github+json" \
  https://api.github.com/repos/$REPO/labels/bug \
  -d '{"color":"d73a4a","description":"Updated"}'
```

## Применение к issue/PR

В UI: правая панель issue/PR → секция **Labels** → выбрать.

Через API:

```bash
curl -s -X POST -H "Authorization: Bearer $TOKEN" \
  -H "Accept: application/vnd.github+json" \
  https://api.github.com/repos/$REPO/issues/42/labels \
  -d '{"labels":["bug","priority/high"]}'
```

## Совет

- Начинай с минимального набора (5–7 лейблов). Добавляй по мере необходимости.
- Не плоди дубли: `bug` и `defect` — выбери один.
- Используй префиксы для категорий (`status/`, `priority/`, `area/`) — UI группирует их визуально.
