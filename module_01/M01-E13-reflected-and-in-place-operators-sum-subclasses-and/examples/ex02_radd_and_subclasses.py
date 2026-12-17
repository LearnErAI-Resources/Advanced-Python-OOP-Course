"""__radd__ lets sum() start from 0; type(self)(...) keeps the subclass."""

from decimal import Decimal


class Money:
    def __init__(self, amount: Decimal | int | str, currency: str = "EUR") -> None:
        self.amount, self.currency = Decimal(amount), currency

    def __repr__(self) -> str:
        return f"{type(self).__name__}('{self.amount}', {self.currency!r})"

    def __add__(self, other: object) -> Money:
        if not isinstance(other, Money):
            return NotImplemented
        if other.currency != self.currency:
            raise ValueError(f"cannot add {self.currency} and {other.currency}")
        return type(self)(self.amount + other.amount, self.currency)

    def __radd__(self, other: object) -> Money:
        if isinstance(other, int) and other == 0:   # sum() starts with the int 0
            return self
        return NotImplemented


costs = [Money("0.0105"), Money("0.0020"), Money("0.0400")]
print(sum(costs))                         # -> Money('0.0525', 'EUR')
print(sum(costs, Money("0")))             # -> Money('0.0525', 'EUR')


class Budget(Money):
    """A Money subclass: arithmetic must not turn it back into Money."""


print(Budget("100") + Money("20"))        # -> Budget('120', 'EUR')
print(Money("20") + Budget("100"))        # -> Money('120', 'EUR')
