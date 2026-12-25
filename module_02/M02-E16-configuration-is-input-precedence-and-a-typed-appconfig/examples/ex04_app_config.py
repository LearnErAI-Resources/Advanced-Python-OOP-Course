"""One frozen AppConfig made of sections; a variant through copy.replace()."""

import copy
from dataclasses import FrozenInstanceError

from ingest_config import AppConfig, ExportConfig, Secret, SourceConfig, WarehouseConfig

config = AppConfig(source=SourceConfig(path="orders.json"),
                   export=ExportConfig(min_amount=10.0),
                   warehouse=WarehouseConfig(api_key=Secret("wh-7Hq2")))
print(config.export)        # -> ExportConfig(min_amount=10.0, dry_run=False, output='orders.jsonl')

try:
    config.export.min_amount = 0.0             # type: ignore[misc]
except FrozenInstanceError:
    print("frozen")                            # -> frozen

rehearsal = copy.replace(config, export=copy.replace(config.export, dry_run=True))
print(rehearsal.export.dry_run, config.export.dry_run)    # -> True False
