"""The composition root loads AppConfig once and gives each component its section."""

from ingest_config import AppConfig, ExportConfig, load_app_config

Order = dict[str, float]


class Exporter:
    """Knows its own section, nothing else: no file, no environment, no global."""

    def __init__(self, settings: ExportConfig) -> None:
        self._settings = settings

    def count(self, orders: list[Order]) -> int:
        return sum(1 for order in orders if order["amount"] >= self._settings.min_amount)


def build_exporter(config: AppConfig) -> Exporter:        # composition root
    return Exporter(config.export)


ORDERS = [{"id": 1, "amount": 12.5}, {"id": 2, "amount": 3.0}]
config = load_app_config('[source]\npath = "orders.json"\n[export]\nmin_amount = 10.0\n',
                     {"INGEST_WAREHOUSE_KEY": "wh-7Hq2"})
print(build_exporter(config).count(ORDERS))               # -> 1
print(Exporter(ExportConfig(min_amount=0.0)).count(ORDERS))   # -> 2
