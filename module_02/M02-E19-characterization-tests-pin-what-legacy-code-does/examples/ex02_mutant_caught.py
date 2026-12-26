"""A harness earns trust by noticing a change: a mutant of the legacy importer."""

import importlib.util
import sys
import tempfile
from pathlib import Path

import legacy_ingest
from snapshot_harness import snapshot

ORDERS = "order_id,customer_id,amount,currency\no1,c1,12.50,EUR\no2,c2,abc,EUR\n"
source = Path("legacy_ingest.py").read_text(encoding="utf-8")

with tempfile.TemporaryDirectory() as tmp:
    root = Path(tmp)
    (root / "mutant.py").write_text(source.replace('"invalid amount"', '"bad amount"'),
                                    encoding="utf-8")       # one small change
    spec = importlib.util.spec_from_file_location("mutant", root / "mutant.py")
    mutant = importlib.util.module_from_spec(spec)
    sys.modules["mutant"] = mutant
    spec.loader.exec_module(mutant)
    (root / "a").mkdir()
    (root / "b").mkdir()
    original = snapshot(legacy_ingest, ORDERS, environ={}, folder=root / "a")
    changed = snapshot(mutant, ORDERS, environ={}, folder=root / "b")

print(original.code == changed.code)        # -> True
print(original.printed == changed.printed)  # -> True
print(original == changed)                  # -> False
print(changed.rejects, end="")              # -> line 3: bad amount
