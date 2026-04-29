# Glossary

Короткий словарь терминов, которые встречаются в этом репо.

## Base

L2-сеть на Optimism stack от Coinbase. Совместима с EVM. https://base.org.

## Base Guild

Сообщество и набор ролей на guild.xyz, привязанных к экосистеме Base. https://guild.xyz/base.

## Branch

Указатель на коммит в Git. Default-ветка обычно `main`.

## Changelog

Файл (`CHANGELOG.md`) с человеческой историей изменений. Стандарт — Keep a Changelog.

## CI

Continuous Integration — автоматический запуск проверок (тесты, линтеры) при каждом push/PR. Здесь — GitHub Actions.

## Commit

Снимок состояния репо + метаданные (автор, время, сообщение).

## Default branch

Ветка, которая считается основной. На GitHub — `main` (раньше был `master`). Контрибьюции считаются именно по ней.

## Fork

Копия чужого репо, с которой ты можешь работать как со своей и предлагать изменения через PR.

## Guild.xyz

Платформа для создания доступа к сообществам через crypto-условия и интеграции (Discord, Telegram, GitHub, etc).

## Lightweight tag / annotated tag

Lightweight — просто метка на коммит. Annotated — содержит автора, дату, сообщение, может быть подписан GPG.

## Merge

Объединение двух веток. Создаёт merge commit с двумя родителями.

## Merge commit

Коммит с двумя (или более) родителями, фиксирующий слияние веток.

## Milestone

Группа issue/PR на GitHub, объединённых под одну веху (обычно релиз).

## OAuth

Стандарт авторизации, через который Guild подключается к GitHub-аккаунту.

## PAT

Personal Access Token. Альтернатива паролю для API/git-операций. Бывают classic и fine-grained.

## PR (Pull Request)

Запрос на слияние ветки в default. На GitHub — основная единица код-ревью.

## Public commit

Коммит в публичном репо на default-ветке, привязанный к верифицированному email аккаунта.

## Rebase

Переписывание истории ветки так, чтобы её коммиты лежали поверх свежего main.

## Repository (repo)

Хранилище проекта в Git: код + история + конфигурация.

## SemVer

Semantic Versioning. Формат `MAJOR.MINOR.PATCH`. https://semver.org.

## SSH key

Пара ключей (приватный + публичный) для аутентификации без пароля.

## Stash

Временное «сохранение» незакоммиченных изменений: `git stash` / `git stash pop`.

## Tag

Именованная метка на конкретный коммит, обычно релиз.

## unittest

Стандартный тестовый фреймворк Python.

## Workflow

Файл в `.github/workflows/*.yml`, описывающий CI-задачу.
