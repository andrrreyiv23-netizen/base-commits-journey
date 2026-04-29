# Tags и Releases

Тэги фиксируют конкретный коммит как «релиз». Releases — это GitHub-фича поверх тэгов.

## Создать тэг

Annotated (с метаданными — рекомендуется):

```bash
git tag -a v0.1.0 -m "First milestone: 25 commits scaffold"
```

Lightweight (просто метка):

```bash
git tag v0.1.0-lw
```

## Запушить тэг

Один:

```bash
git push origin v0.1.0
```

Все:

```bash
git push origin --tags
```

## Удалить тэг

Локально и удалённо:

```bash
git tag -d v0.1.0
git push origin --delete v0.1.0
```

## Releases на GitHub

1. Репо → Releases → **Draft a new release**.
2. **Choose a tag** — выбери существующий или введи новый (создастся автоматически).
3. **Release title** — `v0.1.0 — Foundation`.
4. **Description** — выдержки из `CHANGELOG.md` (или сгенерируй кнопкой «Generate release notes»).
5. Опционально приложи бинарники / архивы.
6. **Publish release**.

## SemVer (Semantic Versioning)

Формат: `MAJOR.MINOR.PATCH`.

- `MAJOR` — несовместимые изменения API.
- `MINOR` — новый функционал, обратно совместимый.
- `PATCH` — багфиксы, обратно совместимые.

Pre-release: `v1.0.0-rc.1`, `v1.0.0-beta.2`.
Build metadata: `v1.0.0+20260101.git.abcd123`.

## Связка с CHANGELOG

Перед тэгом:

1. В `CHANGELOG.md` секция `## [Unreleased]` → переименовать в `## [0.1.0] — 2026-04-29`.
2. Создать новую пустую `## [Unreleased]`.
3. Закоммитить, запушить.
4. `git tag -a v0.1.0 -m "..."` → `git push origin v0.1.0`.
5. Создать GitHub Release из этого тэга.
