# Типовые ошибки и их решения

Шпаргалка по самым частым «git что я наделал?».

## 1. «Я закоммитил не туда»

Только что сделал коммит, а заметил, что не на той ветке.

```bash
git log -1                   # SHA коммита
git reset --hard HEAD~1      # убрать с этой ветки
git switch correct-branch
git cherry-pick <SHA>        # перенести
```

## 2. «Я забыл файл в коммит»

Не пушил ещё:

```bash
git add forgotten_file.md
git commit --amend --no-edit
```

Если уже запушил — лучше отдельным коммитом, не переписывай историю на удалёнке.

## 3. «Сообщение коммита неправильное»

Не запушил:

```bash
git commit --amend            # откроется редактор
```

Запушил — оставь, не трогай. История общая.

## 4. «Я случайно закоммитил секрет»

```bash
git rm --cached .env
echo ".env" >> .gitignore
git commit -m "chore: stop tracking .env"
git push
```

Сразу:
- Отзови ключ/токен на стороне сервиса (он уже считается скомпрометированным).
- Если нужно стереть из истории — `git filter-repo` или [BFG Repo-Cleaner](https://rtyley.github.io/bfg-repo-cleaner/), но это требует force-push и предупреждения коллег.

## 5. «push отклонён, ветка обогнала»

```bash
git pull --rebase origin <branch>
git push
```

Если ребейс ругается на конфликты — разруливай по файлам, потом `git rebase --continue`.

## 6. «detached HEAD»

```bash
git switch -c rescue-branch    # сохранить текущее состояние в новую ветку
```

Иначе при следующем `git switch` все эти коммиты потеряются (точнее, лежат в reflog 30 дней).

## 7. «Я сделал git reset --hard и потерял работу»

```bash
git reflog                     # история всех HEAD-движений
git checkout HEAD@{3}          # вернуться в нужное состояние
git switch -c rescue
```

## Профилактика

- Всегда `git status` перед `commit` и `push`.
- Не используй `--force` без `--force-with-lease`.
- Не делай `git reset --hard`, пока не понял, что именно теряешь.
