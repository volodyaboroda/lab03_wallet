from datetime import datetime
try:
    from colorama import Fore, Style, init
except ImportError:  # Программа может работать и без необязательного цветного вывода
    class _Color:
        CYAN = RED = RESET_ALL = ""

    Fore = Style = _Color()

    def init(*args, **kwargs):
        pass


class Wallet:
    """Электронный кошелёк с защитой баланса и PIN-кода."""

    def __init__(self, owner: str, pin: str, cash: float = 0):
        self.owner = owner                 # public
        self._currency = "руб."            # protected
        self.__cash = 0.0                  # private
        self.__pin = ""                    # private
        self.__history = []                # private

        self.pin = pin
        self.cash = cash

    @property
    def cash(self) -> float:
        """Геттер: возвращает текущий баланс."""
        return self.__cash

    @cash.setter
    def cash(self, value: float) -> None:
        """Сеттер: баланс не может быть отрицательным."""
        if not isinstance(value, (int, float)) or isinstance(value, bool):
            raise TypeError("Баланс должен быть числом.")
        if value < 0:
            raise ValueError("Баланс не может быть отрицательным.")
        self.__cash = float(value)

    @property
    def pin(self) -> str:
        """Проверка PIN выполняется через authenticate; сам PIN не раскрывается."""
        return "****"

    @pin.setter
    def pin(self, value: str) -> None:
        if not isinstance(value, str) or len(value) != 4 or not value.isdigit():
            raise ValueError("PIN-код должен состоять ровно из 4 цифр.")
        self.__pin = value

    def authenticate(self, pin: str) -> bool:
        """Проверяет введённый PIN-код."""
        return isinstance(pin, str) and pin == self.__pin

    def add_income(self, amount: float, description: str = "Пополнение") -> None:
        """Зачисляет доход на кошелёк."""
        self._validate_amount(amount)
        self.__cash += float(amount)
        self.__record("Доход", amount, description)

    def spend(self, amount: float, pin: str, description: str = "Покупка") -> bool:
        """Списывает средства, если PIN верный и денег достаточно."""
        self._validate_amount(amount)
        if not self.authenticate(pin):
            print(Fore.RED + "Ошибка: неверный PIN-код." + Style.RESET_ALL)
            return False
        if amount > self.__cash:
            print(Fore.RED + "Ошибка: недостаточно средств." + Style.RESET_ALL)
            return False
        self.__cash -= float(amount)
        self.__record("Расход", amount, description)
        return True

    def change_pin(self, old_pin: str, new_pin: str) -> bool:
        """Меняет PIN после проверки старого кода."""
        if not self.authenticate(old_pin):
            return False
        self.pin = new_pin
        return True

    def _validate_amount(self, amount: float) -> None:
        if not isinstance(amount, (int, float)) or isinstance(amount, bool):
            raise TypeError("Сумма должна быть числом.")
        if amount <= 0:
            raise ValueError("Сумма операции должна быть больше нуля.")

    def __record(self, operation: str, amount: float, description: str) -> None:
        self.__history.append({
            "date": datetime.now().strftime("%d.%m.%Y %H:%M:%S"),
            "operation": operation,
            "amount": float(amount),
            "description": description,
            "balance": self.__cash,
        })

    def show_history(self) -> None:
        """Выводит историю операций."""
        print("\nИстория операций:")
        if not self.__history:
            print("Операций пока нет.")
            return
        for item in self.__history:
            print(
                f"{item['date']} | {item['operation']}: "
                f"{item['amount']:.2f} {self._currency} | "
                f"{item['description']} | Остаток: "
                f"{item['balance']:.2f} {self._currency}"
            )

    def display_info(self) -> None:
        print(f"\nКошелёк владельца: {self.owner}")
        print(f"Текущий баланс: {self.__cash:.2f} {self._currency}")


def main() -> None:
    init(autoreset=True)
    print(Fore.CYAN + "=== Лабораторная работа №3. Вариант 9 ===")
    wallet = Wallet("Иван", "1234", 1000)

    wallet.display_info()
    wallet.add_income(500, "Зачисление средств")
    wallet.spend(250, "1234", "Покупка продуктов")
    wallet.spend(2000, "1234", "Покупка техники")
    wallet.spend(100, "0000", "Попытка с неверным PIN")
    wallet.display_info()
    wallet.show_history()

    print("\nПроверка смены PIN:")
    print("PIN изменён." if wallet.change_pin("1234", "5678")
          else "Не удалось изменить PIN.")
    print("Авторизация с новым PIN:", wallet.authenticate("5678"))

    print("\nПроверка инвариантов:")
    for description, action in [
        ("Отрицательный баланс", lambda: setattr(wallet, "cash", -10)),
        ("Некорректный PIN", lambda: setattr(wallet, "pin", "12a4")),
    ]:
        try:
            action()
        except (ValueError, TypeError) as error:
            print(f"{description}: {error}")


if __name__ == "__main__":
    main()
