"""A Price value object (STARTER - contains bugs).

Prices flow through the ``ingest`` order pipeline and appear in logs, reports
and dict keys. Two prices are equal only if both amount and currency match.
"""

from decimal import Decimal


class Price:
    """An amount of money in one currency, with two decimal places."""

    def __init__(self, amount: Decimal | int | str, currency: str) -> None:
        self.amount = Decimal(amount)
        self.currency = currency

    def __str__(self) -> str:
        return f"Price({self.amount}, {self.currency})"

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Price):
            return False
        return self.amount == other.amount
