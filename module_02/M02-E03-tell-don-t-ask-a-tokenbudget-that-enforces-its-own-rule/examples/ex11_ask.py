"""Ask: every caller reads the state and applies the rule itself (anti-pattern)."""


class RowBuffer:
    """Collects rows before a bulk write; should never hold more than capacity rows."""

    def __init__(self, capacity: int) -> None:
        self.capacity = capacity
        self.rows: list[dict[str, object]] = []


def load_orders(buffer: RowBuffer, rows: list[dict[str, object]]) -> None:
    for row in rows:
        if len(buffer.rows) < buffer.capacity:   # this caller knows the rule
            buffer.rows.append(row)


def load_retries(buffer: RowBuffer, rows: list[dict[str, object]]) -> None:
    buffer.rows.extend(rows)                     # this one does not


buffer = RowBuffer(capacity=2)
load_orders(buffer, [{"id": 1}])
load_retries(buffer, [{"id": 2}, {"id": 3}])
print(len(buffer.rows), buffer.capacity)         # -> 3 2
