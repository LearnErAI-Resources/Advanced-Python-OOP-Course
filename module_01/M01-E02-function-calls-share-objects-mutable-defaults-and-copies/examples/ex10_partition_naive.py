"""Partition orders by country (naive version, anti-pattern)."""


def partition_by_country(
    orders: list[dict[str, str]], countries: list[str]
) -> dict[str, list[dict[str, str]]]:
    buckets = dict.fromkeys(countries, [])         # bug 1: ONE list for every key
    for order in orders:
        order["country"] = order["country"].strip().upper()  # bug 2: edits input
        buckets[order["country"]].append(order)
    return buckets


raw_orders = [{"id": "o1", "country": " fr"}, {"id": "o2", "country": "DE "}]
buckets = partition_by_country(raw_orders, ["FR", "DE"])

print([order["id"] for order in buckets["FR"]])  # -> ['o1', 'o2']
print(buckets["FR"] is buckets["DE"])            # -> True
print(raw_orders[0])                             # -> {'id': 'o1', 'country': 'FR'}
