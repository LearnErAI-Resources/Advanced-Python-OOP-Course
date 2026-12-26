"""Feature envy: a method that lives on another object's data, then the move."""

import copy
from dataclasses import dataclass
from decimal import ROUND_HALF_UP, Decimal

RATES = {"EUR": Decimal("1.0"), "USD": Decimal("0.9")}
CENT = Decimal("0.01")


class Importer:
    def total_eur(self, order: dict[str, str]) -> Decimal:
        """Anti-pattern: two reads of `order`, nothing of `self`."""
        rate = RATES[order["currency"].upper()]
        return (Decimal(order["amount"]) * rate).quantize(CENT, ROUND_HALF_UP)


@dataclass(frozen=True, slots=True, kw_only=True)
class Order:
    order_id: str
    amount: Decimal
    currency: str

    def in_eur(self, rates: dict[str, Decimal]) -> Order:
        """The behavior next to the data it uses."""
        amount = (self.amount * rates[self.currency]).quantize(CENT, ROUND_HALF_UP)
        return copy.replace(self, amount=amount, currency="EUR")


print(Importer().total_eur({"amount": "19.99", "currency": "usd"}))  # -> 17.99
order = Order(order_id="o2", amount=Decimal("19.99"), currency="USD")
print(order.in_eur(RATES))  # -> Order(order_id='o2', amount=Decimal('17.99'), currency='EUR')
