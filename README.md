# Лабораторная работа №3 — Git и ООП
## Вариант 9. Класс Wallet

Проект моделирует электронный кошелёк. Реализованы учёт доходов и расходов,
проверка PIN-кода, контроль баланса и история операций.

## Требования
- Python 3.10 или новее
- Зависимость: `colorama`

## Запуск
```bash
python -m venv venv
# Windows PowerShell:
venv\Scripts\Activate.ps1
# Linux/macOS:
source venv/bin/activate

pip install -r requirements.txt
python main.py
```

## Тестирование
```bash
python -m unittest -v
```

## Инварианты
- Баланс `cash` не может быть отрицательным.
- PIN-код состоит ровно из четырёх цифр.
- Сумма операции должна быть положительным числом.
- Расход выполняется только при верном PIN и достаточном балансе.

## Инкапсуляция
- `owner` — public.
- `_currency` — protected (соглашение Python).
- `__cash`, `__pin`, `__history` — private (name mangling).
- `cash` и `pin` — свойства с геттерами/сеттерами.

Примечание: если colorama не установлена, программа продолжит работу без цветного оформления вывода.
