class Wallet:
    def __init__(self, owner, currency, cash, pin):
        self.owner = owner
        self._currency = currency
        self.__cash = cash
        self.__pin = pin
        self.__history = []
