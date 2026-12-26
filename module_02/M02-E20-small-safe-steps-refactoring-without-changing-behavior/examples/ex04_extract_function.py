"""One safe step: extract the conversion, then check it against the original method."""

from collections.abc import Mapping

from legacy_ingest import RATES, IngestManager


def to_eur(amount: float, currency: str, rates: Mapping[str, float]) -> float:
    """Extracted from IngestManager._total, rounding unchanged."""
    return round(amount * rates[currency.upper()], 2)


manager = IngestManager.__new__(IngestManager)   # no __init__: no files opened
SAMPLES = [("12.50", "EUR"), ("19.99", "USD"), ("2.675", "eur"), ("10", "GBP")]
same = [to_eur(float(amount), currency, RATES)
        == manager._total({"amount": amount, "currency": currency})
        for amount, currency in SAMPLES]
print(same)                                      # -> [True, True, True, True]
print(to_eur(2.675, "EUR", RATES))               # -> 2.67
