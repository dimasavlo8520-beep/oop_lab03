# Лабораторная работа №3 — Git и ООП (Вариант 9: Wallet)

## Описание
Реализация класса электронного кошелька `Wallet` с инкапсуляцией и учётом доходов/расходов.

## Атрибуты и инварианты
- `owner` (public) — владелец
- `_currency` (protected) — валюта
- `__cash` (private) — баланс (`cash >= 0`)
- `__pin` (private) — PIN-код (ровно 4 цифры)

## Запуск
1. `python -m venv venv`
2. `venv\Scripts\activate`
3. `pip install -r requirements.txt`
4. `python wallet.py`
