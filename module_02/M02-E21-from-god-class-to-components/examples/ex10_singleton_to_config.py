"""Getters on a singleton (anti-pattern), then a frozen config passed as an argument."""

from dataclasses import dataclass
from decimal import Decimal
from pathlib import Path


@dataclass(frozen=True, slots=True, kw_only=True)
class ExportConfig:                        # the ingest v2 shape
    output: Path
    rejects: Path
    min_amount: Decimal
    dry_run: bool


def keep(amounts: list[Decimal], *, export: ExportConfig) -> list[Decimal]:
    """Every input is visible in the signature: no hidden global read."""
    return [amount for amount in amounts if amount >= export.min_amount]


export = ExportConfig(output=Path("orders.jsonl"), rejects=Path("rejects.txt"),
                      min_amount=Decimal("5"), dry_run=False)
print(keep([Decimal("4.00"), Decimal("12.50")], export=export))  # -> [Decimal('12.50')]
print(export.min_amount)                   # -> 5
high_minimum = ExportConfig(output=Path("o.jsonl"), rejects=Path("r.txt"),
                            min_amount=Decimal("20"), dry_run=True)
print(keep([Decimal("12.50")], export=high_minimum), keep([Decimal("12.50")], export=export))  # -> [] [Decimal('12.50')]
