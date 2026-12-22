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
