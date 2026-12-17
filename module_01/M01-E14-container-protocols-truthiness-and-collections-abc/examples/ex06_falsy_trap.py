"""A container with __len__ is false when empty: `if batch:` may skip a real batch."""


class Batch:
    def __init__(self, rows: list[dict[str, str]], source: str) -> None:
        self.rows, self.source = rows, source

    def __len__(self) -> int:
        return len(self.rows)


def load(source: str) -> Batch | None:
    """None if the source is unreachable; a batch, possibly empty, otherwise."""
    return None if source == "down" else Batch([], source)


def commit(batch: Batch | None) -> str:
    if not batch:                       # anti-pattern: empty and missing look alike
        return "skipped"
    return f"committed {len(batch)} rows from {batch.source}"


def commit_fixed(batch: Batch | None) -> str:
    if batch is None:                   # test exactly the case you mean
        return "skipped"
    return f"committed {len(batch)} rows from {batch.source}"


print(commit(load("orders.csv")))        # -> skipped
print(commit_fixed(load("orders.csv")))  # -> committed 0 rows from orders.csv
print(commit_fixed(load("down")))        # -> skipped
