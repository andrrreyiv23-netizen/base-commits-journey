# Pull Request: рабочий процесс

Стандартный flow: ветка → push → PR → review → merge.

## 1. Ветка под задачу

```bash
git switch -c feat/changelog-helper
# делаешь правки
git add scripts/add_changelog_entry.py docs/13-scripts-usage.md PROGRESS.md
git commit -m "feat: add changelog entry helper"
git push -u origin feat/changelog-helper
```

## 2. Открыть PR

После пуша GitHub в терминале выведет ссылку вида `https://github.com/.../compare/feat/changelog-helper`. Кликни — откроется форма.

Заполни:
- **Title** — короткий, повелительный: `feat: add changelog entry helper`.
- **Description** — что и зачем; ссылки на связанные issue (`Closes #12`).
- **Reviewers** — себя/коллегу.
- **Labels** — `enhancement`, `docs`, etc.

## 3. CI и review

После открытия PR:
- CI запустится автоматически (см. вкладку **Checks**).
- Если красный — открой логи, поправь, `git push` в ту же ветку → CI перезапустится сам.
- Reviewer оставит комментарии — отвечай и пушай правки.

## 4. Merge

Три варианта:

| Вариант                | Когда использовать                                                |
|------------------------|-------------------------------------------------------------------|
| **Create merge commit** | По умолчанию для feature-веток с несколькими коммитами.          |
| **Squash and merge**    | Когда коммитов много и они «грязные» (хочется один чистый).      |
| **Rebase and merge**    | Когда коммиты атомарные и ты хочешь сохранить их в линейной истории. |

Для journey-репо лучше **Rebase and merge** или **Create merge commit** — иначе атомарные коммиты схлопнутся, и счётчик не сработает как ожидалось.

## 5. Удалить ветку

После merge — кнопка **Delete branch** на странице PR. Локально:

```bash
git switch main
git pull
git branch -d feat/changelog-helper
```

## Хорошие привычки

- Один PR — одна тема. Не смешиваем «фича» и «рефакторинг».
- Не больше ~400 строк изменений на PR — иначе ревью растягивается.
- В описании PR — скриншот / asciinema / пример вывода, если меняется UX.
