"""The same extraction plus a "while I'm here" fix: the comparison turns red."""

from collections.abc import Mapping
from decimal import ROUND_HALF_UP, Decimal

from legacy_ingest import RATES, IngestManager


def to_eur_and_fix(amount: str, currency: str, rates: Mapping[str, float]) -> float:
    """Extraction AND a rounding change in one step (the mistake)."""
    rate = Decimal(str(rates[currency.upper()]))
    return float((Decimal(amount) * rate).quantize(Decimal("0.01"), ROUND_HALF_UP))


manager = IngestManager.__new__(IngestManager)
SAMPLES = [("12.50", "EUR"), ("19.99", "USD"), ("2.675", "eur"), ("10", "GBP")]
differences = [(amount, manager._total({"amount": amount, "currency": currency}),
                to_eur_and_fix(amount, currency, RATES))
               for amount, currency in SAMPLES
               if to_eur_and_fix(amount, currency, RATES)
               != manager._total({"amount": amount, "currency": currency})]
print(differences)                               # -> [('2.675', 2.67, 2.68)]
