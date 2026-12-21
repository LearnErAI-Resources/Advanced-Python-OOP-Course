"""Tell: the buffer applies its own capacity rule."""


class RowBuffer:
    """Collects rows before a bulk write; never holds more than capacity rows."""

    def __init__(self, capacity: int) -> None:
        self._capacity = capacity
        self._rows: list[dict[str, object]] = []

    def add(self, row: dict[str, object]) -> bool:
        """Store the row; return False, and store nothing, when the buffer is full."""
        if len(self._rows) >= self._capacity:
            return False
        self._rows.append(row)
        return True

    def drain(self) -> list[dict[str, object]]:
        rows, self._rows = self._rows, []
        return rows


buffer = RowBuffer(capacity=2)
pending = [{"id": n} for n in range(3)]
for row in pending:
    if not buffer.add(row):              # tell: the buffer decides
        print("flushing", len(buffer.drain()))  # -> flushing 2
        buffer.add(row)
print(len(buffer.drain()))               # -> 1
