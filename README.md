# Coffee Report

CLI-инструмент для генерации отчётов о потреблении кофе студентами во время сессии.

## Установка

```bash
pip install tabulate          # единственная внешняя зависимость для запуска
pip install pytest pytest-cov # для тестов
```

## Запуск

```bash
# один файл
python main.py --files data/session1.csv --report median-coffee

# несколько файлов (отчёт строится по всем сразу)
python main.py --files data/session1.csv data/session2.csv --report median-coffee
```

Пример вывода:

```
╭──────────────────────┬──────────────────────────╮
│ Студент              │   Медиана трат на кофе   │
├──────────────────────┼──────────────────────────┤
│ Иван Кузнецов        │                    650.0 │
│ Алексей Смирнов      │                    500.0 │
│ Павел Новиков        │                    420.0 │
│ Елена Волкова        │                    310.0 │
│ Дарья Петрова        │                    250.0 │
│ Мария Соколова       │                    120.0 │
╰──────────────────────┴──────────────────────────╯
```

## Тесты

```bash
pytest
pytest --cov=coffee_report --cov-report=term-missing
```

## Добавление нового отчёта

1. Создайте модуль в `coffee_report/reports/`, например `top_sleepers.py`, и реализуйте функцию:
   ```python
   def top_sleepers(rows: list[dict[str, str]]) -> list[dict]:
       ...
   ```
2. Зарегистрируйте её в `coffee_report/registry.py`:
   ```python
   from coffee_report.reports.top_sleepers import top_sleepers
   REPORTS["top-sleepers"] = top_sleepers
   ```
3. Запускайте как обычно: `python main.py --files ... --report top-sleepers`

## Структура проекта

```
coffee_report/        # пакет
  reports/
    median_coffee.py  # логика отчёта
  cli.py              # разбор аргументов
  reader.py           # чтение CSV
  registry.py         # реестр отчётов
  printer.py          # вывод таблицы
main.py               # точка входа
tests/                # pytest-тесты
data/                 # примеры CSV
```
