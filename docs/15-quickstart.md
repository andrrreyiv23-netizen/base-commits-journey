# Quickstart

Минимальный путь от 0 до первого осмысленного коммита.

## Подготовка

```bash
git clone https://github.com/andrrreyiv23-netizen/base-commits-journey.git
cd base-commits-journey

# Локальная настройка имени/почты для этого репо (можно глобально)
git config user.name  "andrrreyiv23-netizen"
git config user.email "andrrreyiv23@gmail.com"
```

> Email должен быть **верифицирован** в Settings → Emails аккаунта `andrrreyiv23-netizen`. Иначе коммиты не привяжутся к аватарке и не зачтутся в счётчик контрибьюций.

## Первый коммит

1. Открой `ROADMAP.md`, выбери ближайшую невыполненную задачу.
2. В `PROGRESS.md` добавь строку:
   ```
   | P-008 | YYYY-MM-DD | docs: add install-git guide | 1) docs/02-install-git.md. 2) Ссылка в docs/README. | docs/02-install-git.md, docs/README.md, PROGRESS.md | 🟡 In progress |
   ```
3. Создай файл, наполни его. Обнови ссылку в `docs/README.md`.
4. Замени статус в `PROGRESS.md` на `✅ Done`.
5. Коммит и пуш:
   ```bash
   git add docs/02-install-git.md docs/README.md PROGRESS.md
   git commit -m "docs: add install git guide"
   git push
   ```

## Проверка

- Открой репо на GitHub → вкладка **Commits**. Твой коммит должен появиться там, с аватаркой.
- Главная страница профиля `andrrreyiv23-netizen` → счётчик в зелёном квадратике + 1.

Если аватарки нет — email в коммите не совпадает с верифицированным email-ом аккаунта. Поправь `git config user.email`, сделай следующий коммит — на нём проверь.
