"""A nightly run where every failure looks the same (anti-pattern)."""

SOURCES = {                                   # simulated files, kept in memory
    "orders": "id,amount\n1,12.5\n2,3.0\n",
    "refunds": "id,amount\n7,abc\n",
}


def parse(text: str) -> list[dict[str, float]]:
    rows = []
    for line in text.strip().splitlines()[1:]:
        order_id, amount = line.split(",")
        rows.append({"id": int(order_id), "amount": float(amount)})
    return rows


class NightlyRun:
    def run(self, names: list[str]) -> tuple[int, int]:
        loaded = failed = 0
        for name in names:
            try:
                rows = parse(SOURCES[name])
                loaded += sum(1 for row in rows if row["amout"] > 0)   # a typo: a bug
            except Exception:                 # missing source, bad data, bug: all one
                failed += 1
        return loaded, failed


print(NightlyRun().run(["orders", "refunds", "customers"]))   # -> (0, 3)
