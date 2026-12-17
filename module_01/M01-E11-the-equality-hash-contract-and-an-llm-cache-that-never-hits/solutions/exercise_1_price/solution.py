"""A Price value object (REFERENCE SOLUTION)."""

from decimal import Decimal

_CENTS = Decimal("0.01")


class Price:
    """An amount of money in one currency, with two decimal places."""

    def __init__(self, amount: Decimal | int | str, currency: str) -> None:
        if isinstance(amount, float):
            raise TypeError("use Decimal, int or str for money, not float")
        code = currency.strip().upper()
        if len(code) != 3 or not code.isalpha():
            raise ValueError(f"currency must be a 3-letter code, got {currency!r}")
        self.amount = Decimal(amount).quantize(_CENTS)  # "9.9" -> Decimal("9.90")
        self.currency = code

    def __repr__(self) -> str:
        return f"Price({str(self.amount)!r}, {self.currency!r})"  # eval-able

    def __str__(self) -> str:
        return f"{self.amount} {self.currency}"

    def __format__(self, spec: str) -> str:
        if not spec:
            return str(self)
        return f"{format(self.amount, spec)} {self.currency}"  # Decimal's spec

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Price):
            return NotImplemented
        return (self.amount, self.currency) == (other.amount, other.currency)

    def __hash__(self) -> int:
        return hash((self.amount, self.currency))  # the fields of __eq__
