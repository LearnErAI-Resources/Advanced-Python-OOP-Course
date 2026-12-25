"""Three abstractions around one format, next to the plain function (anti-pattern)."""

Row = dict[str, object]


class CsvRowFormatter:
    def format(self, row: Row) -> str:
        return ",".join(str(value) for value in row.values())


class RowFormatterFactory:                   # always creates the same object
    def create(self) -> CsvRowFormatter:
        return CsvRowFormatter()


class FormatterRegistry:                     # a registry with one entry
    def __init__(self, factory: RowFormatterFactory) -> None:
        self._factories = {"csv": factory}

    def get(self, name: str) -> CsvRowFormatter:
        return self._factories[name].create()


class ExportService:
    def __init__(self, *, registry: FormatterRegistry) -> None:
        self._registry = registry

    def export(self, rows: list[Row]) -> str:
        formatter = self._registry.get("csv")
        return "\n".join(formatter.format(row) for row in rows)


def export_csv(rows: list[Row]) -> str:      # what the code actually needs
    return "\n".join(",".join(str(value) for value in row.values()) for row in rows)


rows: list[Row] = [{"id": 1, "amount": 12.5}, {"id": 2, "amount": 3.0}]
service = ExportService(registry=FormatterRegistry(RowFormatterFactory()))
print(service.export(rows) == export_csv(rows))      # -> True
