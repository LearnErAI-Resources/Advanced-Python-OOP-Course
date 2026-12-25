"""The nightly export with a composition root: CLI, TOML, environment, pure core, shell."""

import argparse
import json
import tempfile
from collections.abc import Callable, Mapping, Sequence
from datetime import UTC, date, datetime
from pathlib import Path
from typing import Any

from atomic_sink import AtomicFileSink, encode_json_lines
from ingest_config import ConfigError, Layer, load_app_config

Order = dict[str, Any]
Upload = Callable[[str, Mapping[str, str], Path], None]
DEFAULT_CONFIG_PATH = "ingest.toml"


# [start:core]
def select_orders(orders: list[Order], *, min_amount: float, day: date) -> list[Order]:
    """Functional core: the business rule, with no I/O, clock or configuration lookup."""
    return [{**order, "export_day": day.isoformat()}
            for order in orders if order["amount"] >= min_amount]
# [end:core]


# [start:cli]
def parse_cli(argv: Sequence[str]) -> tuple[str, Layer]:
    """The CLI layer holds only the options actually given on the command line."""
    parser = argparse.ArgumentParser(prog="nightly-export")
    parser.add_argument("--config", default=None)
    parser.add_argument("--min-amount", type=float, default=None)
    parser.add_argument("--dry-run", action=argparse.BooleanOptionalAction, default=None)
    args = parser.parse_args(argv)
    given = {"min_amount": args.min_amount, "dry_run": args.dry_run}
    export = {key: value for key, value in given.items() if value is not None}
    return args.config or DEFAULT_CONFIG_PATH, ({"export": export} if export else {})
# [end:cli]


# [start:main]
def main(argv: Sequence[str], environ: Mapping[str, str], *,
         read_text: Callable[[str], str], clock: Callable[[], datetime],
         upload: Upload, folder: Path) -> int:
    """Composition root and imperative shell; returns the number of exported orders."""
    config_path, cli = parse_cli(argv)
    config = load_app_config(read_text(config_path), environ, cli)   # before the job's I/O
    orders = json.loads(read_text(config.source.path))
    selected = select_orders(orders, min_amount=config.export.min_amount,
                             day=clock().date())
    if config.export.dry_run:
        return len(selected)
    target = folder / config.export.output
    with AtomicFileSink(target, encode_json_lines) as sink:
        sink.write_many(selected)
    headers = {"Authorization": f"Bearer {config.warehouse.api_key.reveal()}"}
    upload(config.warehouse.url, headers, target)
    return len(selected)
# [end:main]


# [start:demo]
FILES = {"ingest.toml": '[source]\npath = "orders.json"\n[export]\nmin_amount = 5.0\n',
         "orders.json": json.dumps([{"id": 1, "amount": 12.5}, {"id": 2, "amount": 3.0}])}
ENVIRON = {"INGEST_WAREHOUSE_KEY": "wh-7Hq2", "INGEST_DRY_RUN": "true", "PATH": "/usr/bin"}
uploaded: list[str] = []


def run(argv: list[str], environ: Mapping[str, str] = ENVIRON) -> int:
    with tempfile.TemporaryDirectory() as folder:
        return main(argv, environ, read_text=FILES.__getitem__, folder=Path(folder),
                    clock=lambda: datetime(2026, 11, 20, 23, 30, tzinfo=UTC),
                    upload=lambda url, headers, path: uploaded.append(url))


print(run([]))                                 # -> 1
print(run(["--min-amount", "0"]))              # -> 2
print(run(["--no-dry-run"]), uploaded)         # -> 1 ['https://warehouse.example.com/upload']
print(load_app_config(FILES["ingest.toml"], ENVIRON).warehouse.api_key)    # -> ***
try:
    run([], {**ENVIRON, "INGEST_MIN_AMOUNT_EUR": "5"})
except ConfigError as error:
    print(error)                               # -> environment INGEST_MIN_AMOUNT_EUR: unknown variable
# [end:demo]
