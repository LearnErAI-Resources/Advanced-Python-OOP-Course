"""__repr__ is for developers, __str__ for end users."""

from decimal import Decimal


class PlainPrice:
    def __init__(self, amount: Decimal, currency: str) -> None:
        self.amount, self.currency = amount, currency


class Price:
    def __init__(self, amount: Decimal, currency: str) -> None:
        self.amount, self.currency = amount, currency

    def __repr__(self) -> str:
        return f"Price(amount={self.amount!r}, currency={self.currency!r})"

    def __str__(self) -> str:
        return f"{self.amount} {self.currency}"


plain = PlainPrice(Decimal("9.90"), "EUR")
print(repr(plain).startswith("<__main__.PlainPrice object at 0x"))  # -> True

price = Price(Decimal("9.90"), "EUR")
print(repr(price))         # -> Price(amount=Decimal('9.90'), currency='EUR')
print(price)               # -> 9.90 EUR
print(f"debug: {price!r}") # -> debug: Price(amount=Decimal('9.90'), currency='EUR')
print([price])             # -> [Price(amount=Decimal('9.90'), currency='EUR')]
