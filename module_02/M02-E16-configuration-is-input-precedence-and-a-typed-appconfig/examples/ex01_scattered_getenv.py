"""Configuration read deep inside business code (anti-pattern)."""

import os

Order = dict[str, float]


def select_orders(orders: list[Order]) -> list[Order]:
    """Business code that looks the setting up itself, on every call."""
    min_amount = float(os.environ.get("EXPORT_MIN_AMOUNT", "0"))
    return [order for order in orders if order["amount"] >= min_amount]


orders = [{"id": 1, "amount": 12.5}, {"id": 2, "amount": 3.0}]     # orders under 5 are tests

os.environ["EXPORT_MIN_AMOUNT"] = "5"
print(len(select_orders(orders)))              # -> 1

del os.environ["EXPORT_MIN_AMOUNT"]            # the deployment renames the variable...
os.environ["INGEST_MIN_AMOUNT"] = "5"
print(len(select_orders(orders)))              # -> 2
