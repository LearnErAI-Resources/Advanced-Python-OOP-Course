"""RecordKey for deduplication (REFERENCE SOLUTION)."""

from collections.abc import Iterable, Mapping
from typing import Any, Self


class RecordKey:
    """Business identity of a customer record. Do not modify its attributes."""

    def __init__(self, email: str, country: str) -> None:
        self.email = email.strip().lower()
        self.country = country.strip().upper()

    @classmethod
    def from_record(cls, record: Mapping[str, Any]) -> Self:
        """Build the key of a raw record."""
        missing = [name for name in ("email", "country") if not record.get(name)]
        if missing:
            # Name the fields, not the content: records hold personal data.
            raise ValueError(f"record {record.get('id', '?')!r} has no "
                             f"{', '.join(missing)}")
        return cls(record["email"], record["country"])

    def __repr__(self) -> str:
        return f"RecordKey({self.email!r}, {self.country!r})"

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, RecordKey):
            return NotImplemented
        return (self.email, self.country) == (other.email, other.country)

    def __hash__(self) -> int:
        return hash((self.email, self.country))


def deduplicate(records: Iterable[Mapping[str, Any]]) -> list[dict[str, Any]]:
    """Keep the first record of each key, in input order; return copies."""
    seen: set[RecordKey] = set()  # O(1) membership, thanks to __hash__
    result = []
    for record in records:
        key = RecordKey.from_record(record)
        if key not in seen:
            seen.add(key)
            result.append(dict(record))
    return result


def group_by_key(
    records: Iterable[Mapping[str, Any]],
) -> dict[RecordKey, list[dict[str, Any]]]:
    """Map each key to copies of all its records, in input order."""
    groups: dict[RecordKey, list[dict[str, Any]]] = {}
    for record in records:
        groups.setdefault(RecordKey.from_record(record), []).append(dict(record))
    return groups
