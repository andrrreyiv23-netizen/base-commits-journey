# tools/

CLI-инструменты для работы над journey-репо.

## coach.py

Маленький помощник:

```bash
python3 tools/coach.py progress    # сколько коммитов и до цели
python3 tools/coach.py today       # что коммитили сегодня
python3 tools/coach.py next        # ближайшие задачи из JOURNEY_PLAN
python3 tools/coach.py help        # справка
```

Не имеет внешних зависимостей. Использует `git` через `subprocess`.

## Идеи на расширение

- `coach pace` — средний темп коммитов / день за неделю.
- `coach due` — что-то нужное на текущую неделю по ROADMAP.
- `coach summary` — генератор раздела для CHANGELOG из последних N коммитов.

## Как добавить свою команду

1. В `coach.py` добавь функцию `cmd_<name>() -> int`.
2. Зарегистрируй её в `handlers` в `main`.
3. Покрой тестами в `tests/test_coach.py`.
4. Обнови этот README.
