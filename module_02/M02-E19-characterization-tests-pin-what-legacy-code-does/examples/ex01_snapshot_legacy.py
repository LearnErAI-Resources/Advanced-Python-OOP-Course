"""The first characterization test: run the legacy importer, record every channel."""

import tempfile
from pathlib import Path

import legacy_ingest
from snapshot_harness import snapshot

ORDERS = ("order_id,customer_id,amount,currency\n"
          "o1,c1,12.50,EUR\no2,c2,abc,EUR\no3,c3,2.675,EUR\n")

with tempfile.TemporaryDirectory() as folder:
    shot = snapshot(legacy_ingest, ORDERS, environ={}, folder=Path(folder))

print(shot.code, shot.raised)          # -> 1 None
print(shot.printed, end="")            # -> 2 written, 1 rejected
print(shot.rejects, end="")            # -> line 3: invalid amount
print(shot.output.splitlines()[1])     # -> {"order_id": "o3", "customer_id": "c3", "amount_eur": "2.67"}
