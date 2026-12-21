"""The counter by composition: it wraps a sink and relies only on its public methods."""


class ListSink:
    """The same version 2 library class: write_many calls write."""

    def __init__(self) -> None:
        self.rows: list[dict[str, object]] = []

    def write(self, row: dict[str, object]) -> None:
        self.rows.append(row)

    def write_many(self, rows: list[dict[str, object]]) -> None:
        for row in rows:
            self.write(row)


class CountingSink:
    """Counts the rows it forwards; the wrapped sink's internals do not matter."""

    def __init__(self, sink: ListSink) -> None:
        self._sink = sink                    # has-a: the wrapped sink
        self._count = 0

    @property
    def count(self) -> int:
        return self._count

    def write(self, row: dict[str, object]) -> None:
        self._sink.write(row)                # explicit delegation
        self._count += 1

    def write_many(self, rows: list[dict[str, object]]) -> None:
        self._sink.write_many(rows)          # whatever it calls inside, we count once
        self._count += len(rows)


inner = ListSink()
sink = CountingSink(inner)
sink.write_many([{"id": 1}, {"id": 2}])
sink.write({"id": 3})
print(len(inner.rows), sink.count)           # -> 3 3
