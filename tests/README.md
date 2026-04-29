# Tests

Юнит-тесты для скриптов из `scripts/`. Используется `unittest` из stdlib, без зависимостей.

## Запуск

Из корня репо:

```bash
python3 -m unittest discover -s tests -v
```

Или через Make:

```bash
make test
```

## Структура

- `test_<script>.py` — тесты для соответствующего скрипта.
- `fixtures/` — статические данные (битый Markdown, валидный CHANGELOG, etc).
- `__init__.py` — пустой, чтобы `tests/` был импортируемым пакетом.

## Соглашения

- Класс называется `Test<ScriptName>`.
- Метод — `test_<behavior>` (`test_returns_zero_when_clean`, `test_detects_trailing_whitespace`).
- Один тест — одно поведение.
- Изоляция файловой системы — через `tempfile.TemporaryDirectory()`.

См. также [docs/28-testing.md](../docs/28-testing.md).
