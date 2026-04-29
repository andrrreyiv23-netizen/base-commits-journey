# Аутентификация по SSH

Альтернатива HTTPS: ключевая аутентификация. Удобна, если работаешь с git много и/или из разных машин.

## 1. Сгенерировать ключ

Современный алгоритм — `ed25519`.

```bash
ssh-keygen -t ed25519 -C "andrrreyiv23@gmail.com"
```

- Файл по умолчанию: `~/.ssh/id_ed25519`.
- Парольная фраза — рекомендуется (защита, если ключ украдут).

## 2. Добавить публичный ключ в GitHub

```bash
cat ~/.ssh/id_ed25519.pub
```

Скопируй вывод (начинается с `ssh-ed25519 AAA...`). Затем https://github.com/settings/keys → **New SSH key** → вставь.

## 3. Проверить

```bash
ssh -T git@github.com
# Hi andrrreyiv23-netizen! You've successfully authenticated...
```

## 4. Использовать SSH-урлы

```bash
git remote -v
# origin  https://github.com/...   (fetch)

git remote set-url origin git@github.com:andrrreyiv23-netizen/base-commits-journey.git
```

Или клонировать сразу через SSH:

```bash
git clone git@github.com:andrrreyiv23-netizen/base-commits-journey.git
```

## ssh-agent

Чтобы не вводить парольную фразу каждый раз:

```bash
eval "$(ssh-agent -s)"
ssh-add ~/.ssh/id_ed25519
```

На macOS можно добавить ключ в Keychain:

```bash
ssh-add --apple-use-keychain ~/.ssh/id_ed25519
```

## Если что-то не работает

- `ssh -vT git@github.com` — verbose-лог поможет понять, какой ключ Git пытается использовать.
- Проверь `~/.ssh/config` на наличие правил, перенаправляющих github.com на другой ключ.
