# Тесты

В проекте используется `unittest` из stdlib. Без сторонних зависимостей.

## Структура

```
tests/
├── __init__.py
├── README.md
├── fixtures/
│   └── ...
├── test_check_links.py
├── test_check_markdown_hygiene.py
└── ...
```

- `__init__.py` пустой — делает папку пакетом, чтобы discovery нашла тесты.
- `fixtures/` — статические данные для тестов (битые ссылки, грязный Markdown, etc).
- Имя файла начинается с `test_`, имя класса — с `Test`.

## Запуск

```bash
# Из корня репо
python3 -m unittest discover -s tests -v

# Конкретный файл
python3 -m unittest tests.test_check_links -v

# Конкретный тест
python3 -m unittest tests.test_check_links.TestCheckLinks.test_skip_external -v
```

## Минимальный пример

```python
import unittest
from scripts.check_links import is_external

class TestCheckLinks(unittest.TestCase):
    def test_external_http(self):
        self.assertTrue(is_external("https://example.com"))

    def test_internal(self):
        self.assertFalse(is_external("docs/foo.md"))

if __name__ == "__main__":
    unittest.main()
```

## Покрытие

```bash
pip install coverage
coverage run -m unittest discover -s tests
coverage report -m
coverage html      # подробный HTML-отчёт в htmlcov/
```

В CI достаточно `coverage report --fail-under=80`.

## Лучшие практики

- Один тест → одна проверка. Не пихай 5 ассертов в один.
- Имена тестов описывают поведение: `test_returns_zero_when_no_broken_links`, не `test_main`.
- Используй `setUp` / `tearDown` или `tempfile.TemporaryDirectory()` для изоляции файлов.
- Не делай тесты, зависящие от сети — без необходимости. Если уж надо — `unittest.mock` или маркер `@unittest.skipIf(...)`.

## CI

Workflow `ci.yml` запускает discover после линтеров:

```yaml
- name: Run unit tests
  run: python3 -m unittest discover -s tests -v
```
