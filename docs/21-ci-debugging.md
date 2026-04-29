# Отладка CI

CI красный — что делать.

## Где смотреть

Репо → вкладка **Actions** → выбери workflow run → step с красным крестом → **Logs**.

## Типовые ошибки

### `command not found: python`

Образ не имеет нужной версии Python. Добавь в job:

```yaml
- uses: actions/setup-python@v5
  with:
    python-version: "3.11"
```

### `Permission denied`

Скрипт не исполняемый. В Linux:

```bash
chmod +x scripts/foo.sh
```

И коммить с правами:

```bash
git update-index --chmod=+x scripts/foo.sh
```

Или запускай через `python3 scripts/foo.py` вместо `./scripts/foo.py`.

### `Module not found`

Нужная библиотека не установлена. Если у тебя `requirements.txt`:

```yaml
- run: pip install -r requirements.txt
```

Для journey-репо мы держим скрипты на чистом stdlib — установок не требуется.

### `unittest discover` не находит тесты

Проверь:

- В `tests/__init__.py` есть пустой файл (делает папку пакетом).
- Имена файлов начинаются на `test_`.
- Запускаешь из корня репо: `python3 -m unittest discover -s tests -v`.

### Workflow вообще не запускается

- Проверь YAML: `actionlint` или https://rhysd.github.io/actionlint.
- Триггеры (`on: push`) совпадают с веткой/событием?
- Нет ли в репо одноимённого `*.yml.disabled` или комментария `# DISABLED`?

## Пере-запуск

- Кнопка **Re-run all jobs** в правом верхнем углу страницы run.
- Или закрыть/открыть PR заново.
- Или сделать пустой коммит: `git commit --allow-empty -m "ci: rerun"` — но для journey-репо мы избегаем пустых коммитов; лучше чуть подправить файл.

## Ускорение CI

- Кешируй pip / npm: `actions/cache@v4`.
- Используй матрицу только когда нужно (3 версии Python — медленнее, чем одна).
- Вынеси долгие проверки в отдельный job, чтобы быстрые запускались параллельно.
