"""Partition orders by country, without shared state."""

from collections.abc import Iterable, Mapping


def partition_by_country(
    orders: Iterable[Mapping[str, str]], countries: Iterable[str]
) -> dict[str, list[dict[str, str]]]:
    """Group orders by normalized country code; the input is never modified."""
    buckets: dict[str, list[dict[str, str]]] = {code: [] for code in countries}
    for order in orders:
        country = order["country"].strip().upper()
        buckets[country].append({**order, "country": country})  # a new dict
    return buckets


raw_orders = [{"id": "o1", "country": " fr"}, {"id": "o2", "country": "DE "}]
buckets = partition_by_country(raw_orders, ["FR", "DE"])

print([order["id"] for order in buckets["FR"]])  # -> ['o1']
print(buckets["FR"] is buckets["DE"])            # -> False
print(raw_orders[0])                             # -> {'id': 'o1', 'country': ' fr'}
