# Решение merge-конфликтов

Конфликт — это нормально. Главное — не паниковать и не делать `git reset --hard`.

## Когда возникает

```bash
git merge feat/branch
# Auto-merging path/file.md
# CONFLICT (content): Merge conflict in path/file.md
# Automatic merge failed; fix conflicts and then commit the result.
```

## Маркеры в файле

```
<<<<<<< HEAD
твоя версия (то, что в текущей ветке)
=======
их версия (то, что в feat/branch)
>>>>>>> feat/branch
```

## Алгоритм решения

1. `git status` — список конфликтных файлов.
2. Открой каждый, реши, что оставить:
   - твоё, их, или оба варианта в каком-то синтезе.
   - **Удали маркеры** `<<<<<<<`, `=======`, `>>>>>>>`.
3. После правки:
   ```bash
   git add path/file.md
   ```
4. Когда все конфликтные файлы добавлены:
   ```bash
   git commit              # для merge — без -m, откроется заготовленное сообщение
   # или
   git rebase --continue   # для rebase
   ```

## Если конфликт в rebase

```bash
git rebase main
# CONFLICT...
# (правка)
git add ...
git rebase --continue
# или отменить весь rebase
git rebase --abort
```

## Полезные настройки

```bash
git config --global merge.conflictstyle diff3     # показывает «base» версию между HEAD и их
git config --global rerere.enabled true           # запоминает решения конфликтов
```

## Mergetool

Если правки руками тяжело — `git mergetool` запустит GUI-инструмент (kdiff3, meld, p4merge, VS Code).

```bash
git config --global merge.tool vscode
git config --global mergetool.vscode.cmd 'code --wait $MERGED'
git mergetool
```

## Профилактика

- Чаще подтягивай main: `git rebase main` в свою ветку.
- Дроби большие PR на маленькие.
- Договаривайся с коллегами, кто работает над пересекающимися файлами.
