"""The nightly export as a script: global settings, a hidden clock, I/O everywhere (anti-pattern)."""

import json
import os
import tempfile
from datetime import datetime
from pathlib import Path

for old_name in ("EXPORT_MIN_AMOUNT", "EXPORT_OUTPUT"):
    os.environ.pop(old_name, None)            # the old names are gone
os.environ["INGEST_MIN_AMOUNT"] = "5"          # the deployment, after a rename
os.environ["INGEST_WAREHOUSE_KEY"] = "wh-7Hq2"

# [start:script]
SETTINGS = {                                   # filled at import time
    "min_amount": float(os.environ.get("EXPORT_MIN_AMOUNT", "0")),   # the old name
    "warehouse_key": os.environ.get("INGEST_WAREHOUSE_KEY", ""),
    "output": os.environ.get("EXPORT_OUTPUT", "orders.jsonl"),
}


def export(source: Path, folder: Path) -> int:
    day = datetime.now().date().isoformat()   # a hidden input
    orders = json.loads(source.read_text(encoding="utf-8"))
    kept = [order for order in orders if order["amount"] >= SETTINGS["min_amount"]]
    target = folder / f"{day}-{SETTINGS['output']}"
    target.write_text("".join(json.dumps(order) + "\n" for order in kept), encoding="utf-8")
    return len(kept)
# [end:script]


# [start:demo]
print(SETTINGS)     # -> {'min_amount': 0.0, 'warehouse_key': 'wh-7Hq2', 'output': 'orders.jsonl'}
with tempfile.TemporaryDirectory() as folder:
    source = Path(folder) / "orders.json"
    source.write_text(json.dumps([{"id": 1, "amount": 12.5}, {"id": 2, "amount": 3.0}]))
    print(export(source, Path(folder)))        # -> 2
# [end:demo]
