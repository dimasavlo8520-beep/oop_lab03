class Wallet:
    def __init__(self, owner, currency, cash, pin):
        self.owner = owner
        self._currency = ""
        self.__cash = 0.0
        self.__pin = ""
        self.__history = []

        self.currency = currency
        self.cash = cash
        self.pin = pin

    @property
    def currency(self):
        return self._currency

    @property
    def cash(self):
        return self.__cash

    @property
    def pin(self):
        return "****"

    @currency.setter
    def currency(self, value):
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Валюта не может быть пустой")
        self._currency = value.strip().upper()

    @cash.setter
    def cash(self, value):
        if value < 0:
            raise ValueError("Баланс не может быть отрицательным")
        self.__cash = float(value)

    @pin.setter
    def pin(self, value):
        pin_str = str(value)
        if not (pin_str.isdigit() and len(pin_str) == 4):
            raise ValueError("PIN должен состоять из 4 цифр")
        self.__pin = pin_str

    def check_pin(self, entered_pin):
        return str(entered_pin) == self.__pin

    def deposit(self, amount, description="Пополнение"):
        if amount <= 0:
            raise ValueError("Сумма должна быть больше нуля")
        self.__cash += amount
        self.__history.append(("income", amount, description))
        print(f"+{amount:.2f} {self._currency} ({description})")

    def withdraw(self, amount, entered_pin, description="Покупка"):
        if not self.check_pin(entered_pin):
            print("Ошибка: неверный PIN-код")
            return False
        if amount <= 0:
            raise ValueError("Сумма должна быть больше нуля")
        if amount > self.__cash:
            print(f"Недостаточно средств (доступно: {self.__cash:.2f} {self._currency})")
            return False

        self.__cash -= amount
        self.__history.append(("expense", amount, description))
        print(f"-{amount:.2f} {self._currency} ({description})")
        return True

    def calculate_total_income(self):
        return sum(op[1] for op in self.__history if op[0] == "income")

    def calculate_total_expense(self):
        return sum(op[1] for op in self.__history if op[0] == "expense")

    def display_info(self):
        print(f"\n--- Кошелек: {self.owner} ---")
        print(f"Баланс: {self.__cash:.2f} {self._currency}")
        print(f"Доходы: +{self.calculate_total_income():.2f} {self._currency}")
        print(f"Расходы: -{self.calculate_total_expense():.2f} {self._currency}")
