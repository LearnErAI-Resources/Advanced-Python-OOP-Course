"""Configuration loaded into a global at import time (anti-pattern)."""

import os

os.environ["INGEST_MIN_AMOUNT"] = "10"         # set by the deployment, before the import

CONFIG = {"min_amount": float(os.environ["INGEST_MIN_AMOUNT"])}   # read once, at import


def select_orders(orders: list[dict[str, float]]) -> list[dict[str, float]]:
    return [order for order in orders if order["amount"] >= CONFIG["min_amount"]]


orders = [{"id": 1, "amount": 12.5}, {"id": 2, "amount": 3.0}]
print(len(select_orders(orders)))              # -> 1

os.environ["INGEST_MIN_AMOUNT"] = "0"          # a test changes the environment...
print(len(select_orders(orders)))              # -> 1

CONFIG["min_amount"] = 0.0                     # ...so it patches the global, and must undo it
print(len(select_orders(orders)))              # -> 2
