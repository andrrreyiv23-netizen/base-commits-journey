# Установка Git

Минимальные шаги, чтобы получить рабочий `git` в командной строке на всех трёх системах.

## macOS

```bash
xcode-select --install         # Apple Command Line Tools — даёт git
# или
brew install git               # свежая версия через Homebrew
```

Проверка: `git --version`. Если устарел — `brew upgrade git`.

## Windows

1. Скачай https://git-scm.com/download/win.
2. В установщике оставь дефолты, кроме:
   - **Default editor** → выбери удобный (VS Code, если установлен).
   - **Adjusting your PATH environment** → «Git from the command line and also from 3rd-party software».
   - **Choosing the SSH executable** → «Use bundled OpenSSH».
   - **Configuring the line ending conversions** → `core.autocrlf=true` (рекомендация для Windows).
3. После установки: открой Git Bash, проверь `git --version`.

## Linux (Debian/Ubuntu)

```bash
sudo apt update
sudo apt install git
```

Свежие версии — через PPA:

```bash
sudo add-apt-repository ppa:git-core/ppa
sudo apt update
sudo apt install git
```

## Первичная настройка

```bash
git config --global user.name  "andrrreyiv23-netizen"
git config --global user.email "andrrreyiv23@gmail.com"
git config --global init.defaultBranch main
git config --global pull.rebase false
```

`user.email` обязательно должен совпадать с верифицированным email в Settings → Emails GitHub-аккаунта.
