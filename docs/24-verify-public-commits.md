# Как проверить, что коммит публичный

Быстрая самопроверка перед верификацией в Guild.

## 1. Репозиторий публичный

Открой страницу репо. Справа от имени должна быть надпись **Public** (или вообще никакой). Если **Private** — Settings → Danger zone → Change visibility.

## 2. Коммит в default-ветке

```bash
git branch --show-current        # должна быть main
git log -1 --oneline             # последний коммит
```

Открой `https://github.com/<account>/<repo>/commits/main` — твой коммит должен быть в списке.

## 3. Аватар автора стоит

На странице коммита (`/commit/<SHA>`) вверху должен быть твой аватар. Если стоит безликий серый кружок — email коммита не верифицирован.

Исправление:

```bash
git log -1 --format='%ae'                # узнать email коммита
# https://github.com/settings/emails — добавить и подтвердить
git config user.email "<verified-email>"
# следующий коммит будет привязан правильно
```

## 4. Контрибьюция засчитана

- Профиль `https://github.com/andrrreyiv23-netizen` → блок «contributions». На день коммита должен быть зелёный квадратик.
- Если квадратик серый — пройди checklist выше.

## 5. API double-check

```bash
curl -s https://api.github.com/repos/<owner>/<repo>/commits/<SHA> \
  | python3 -c "import sys,json; d=json.load(sys.stdin); print('author.login=',d['author']['login']); print('committer.login=',d.get('committer',{}).get('login'))"
```

Если `author.login = andrrreyiv23-netizen` — коммит точно привязан к аккаунту. Это самый надёжный сигнал.

## Частые «не работает»

- Email не верифицирован.
- Email верифицирован, но `git config user.email` другой → новый коммит сделай и проверь его.
- Репо приватный.
- Коммит на feature-ветке, не смержен в main.
- Профиль показывает «Include private contributions» = off, и коммиты из приватного репо не светятся (не наш случай — у нас публичный).
