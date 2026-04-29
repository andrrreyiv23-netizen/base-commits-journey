# Чек-лист верификации в Base Guild

Финальный чек перед нажатием «Verify» на https://guild.xyz/base.

## Перед проверкой

1. **Репозиторий публичный.**
   Проверка: на странице репо — справа нет надписи «Private». Иначе Settings → Danger zone → Change visibility.
2. **Default-ветка `main`.**
   Settings → Branches → Default branch.
3. **Достаточно коммитов на default-ветке.**
   Главная страница репо → счётчик «N commits» рядом с веткой. Должно быть ≥ требуемого порога (обычно 100).
4. **Все коммиты привязаны к твоему аккаунту.**
   Открой `https://github.com/<account>/<repo>/commits/main` — у каждого коммита должен быть твой аватар. Если у некоторых аватара нет — email не верифицирован, см. [docs/11](11-public-commits-how-counted.md).
5. **Аккаунт совпадает с тем, что подключён в Guild.**
   На guild.xyz → профиль → Connected accounts → проверь login GitHub.

## Подключение

1. https://guild.xyz/base → войти через кошелёк (тот, который будет связан с верификацией).
2. Профиль → Connect account → GitHub → авторизация OAuth.
3. На странице роли с requirement «GitHub commits» — кнопка **Check requirements** или **Verify**.

## Что делать, если verify не проходит

- **«not enough commits»** — не хватает на default-ветке. Добавь до порога. Подожди 1-2 минуты, GitHub API кешируется.
- **«repository is private»** — переключи на Public.
- **«no GitHub account linked»** — отвяжи и привяжи заново (часто помогает).
- **Verify висит больше 5 минут** — обнови страницу, попробуй снова.

## После успешной верификации

- В профиле Guild появится badge / role.
- Если требование изменится (например, поднимут порог) — Guild может сделать re-verify автоматически.
