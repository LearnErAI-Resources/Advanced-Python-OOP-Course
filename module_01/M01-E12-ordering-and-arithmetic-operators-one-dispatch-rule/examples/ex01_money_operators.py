"""Arithmetic operators return a new object, or NotImplemented for unknown types."""

from decimal import Decimal


class Money:
    def __init__(self, amount: Decimal | int | str, currency: str = "EUR") -> None:
        self.amount, self.currency = Decimal(amount), currency

    def __repr__(self) -> str:
        return f"Money('{self.amount}', {self.currency!r})"

    def __add__(self, other: object) -> Money:
        if not isinstance(other, Money):
            return NotImplemented
        if other.currency != self.currency:
            raise ValueError(f"cannot add {self.currency} and {other.currency}")
        return Money(self.amount + other.amount, self.currency)

    def __mul__(self, factor: object) -> Money:
        if isinstance(factor, bool) or not isinstance(factor, int | Decimal):
            return NotImplemented
        return Money(self.amount * factor, self.currency)

    __rmul__ = __mul__                       # 3 * price works like price * 3


print(Money("9.90") + Money("0.10"))         # -> Money('10.00', 'EUR')
print(Money("9.90") * 3, 3 * Money("9.90"))  # -> Money('29.70', 'EUR') Money('29.70', 'EUR')
try:
    print(Money("1") + 1)
except TypeError as error:
    print(error)       # -> unsupported operand type(s) for +: 'Money' and 'int'
try:
    print(Money("1", "EUR") + Money("1", "USD"))
except ValueError as error:
    print(error)                             # -> cannot add EUR and USD
