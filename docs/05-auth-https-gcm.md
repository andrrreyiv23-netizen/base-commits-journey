# Аутентификация HTTPS через Git Credential Manager

Удобный вариант для тех, кто не хочет возиться с SSH-ключами.

## Что такое GCM

Git Credential Manager (GCM) — официальный credential helper от Microsoft/GitHub. Он хранит токены в системном хранилище:
- macOS — Keychain
- Windows — Credential Manager
- Linux — secretservice / GPG / plaintext (на выбор)

## Установка

- **Windows**: входит в Git for Windows (см. [docs/02-install-git.md](02-install-git.md)).
- **macOS**: `brew install --cask git-credential-manager`.
- **Linux**: см. [официальный гайд](https://github.com/git-ecosystem/git-credential-manager).

## Настройка

```bash
git config --global credential.helper manager
```

При первом `git push` GCM откроет браузер, попросит залогиниться в GitHub, выпустит OAuth-токен и запомнит его. В следующий раз — пуш молча.

## Альтернатива: Personal Access Token (PAT)

Если GCM нельзя — выпускай PAT:

1. https://github.com/settings/tokens → **Generate new token (classic)** или **fine-grained**.
2. Scope: для приватных репо нужен `repo`. Для публичных — `public_repo`.
3. Срок: 30–90 дней (короче — безопаснее).
4. Скопируй токен сразу — больше его не покажут.

Использование:

```bash
git push https://github.com/andrrreyiv23-netizen/repo.git
# Username: andrrreyiv23-netizen
# Password: <вставь токен>
```

## Безопасность

- Никогда не коммить токен в репо.
- Не вставляй токен в чаты, мессенджеры — он сразу попадает в логи.
- Если случайно засветил — сразу отзови на https://github.com/settings/tokens.
