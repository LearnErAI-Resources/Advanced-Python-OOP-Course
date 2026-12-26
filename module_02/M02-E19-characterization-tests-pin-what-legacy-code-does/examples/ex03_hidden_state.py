"""The singleton keeps the first settings it saw (anti-pattern): hidden state."""

import os

from legacy_ingest import Settings

os.environ.pop("INGEST_MIN_AMOUNT", None)
print(Settings.get_instance().get_min_amount())     # -> 0.0

os.environ["INGEST_MIN_AMOUNT"] = "15"               # a test sets its own value...
print(Settings.get_instance().get_min_amount())     # -> 0.0

Settings._instance = None                            # ...so the harness must reset
print(Settings.get_instance().get_min_amount())     # -> 15.0
