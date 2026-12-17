"""RecordKey for deduplication (STARTER - contains bugs).

The same customer reaches ``ingest`` from several sources, with different
spellings: " Ada@Example.com" in France, "ada@example.com" in "fr". A
``RecordKey`` is the business identity of a record: normalized email + country.
"""

from collections.abc import Iterable, Mapping
from typing import Any


class RecordKey:
    """Business identity of a customer record."""

    def __init__(self, email: str, country: str) -> None:
        self.email = email.strip().lower()
        self.country = country

    @classmethod
    def from_record(cls, record: Mapping[str, Any]) -> RecordKey:
        """Build the key of a raw record."""
        return RecordKey(record["email"], record["country"])

    def __eq__(self, other: object) -> bool:
        return (self.email, self.country) == (other.email, other.country)


def deduplicate(records: Iterable[Mapping[str, Any]]) -> list[dict[str, Any]]:
    """Keep the first record of each key, in input order."""
    seen = []
    result = []
    for record in records:
        key = RecordKey.from_record(record)
        if key not in seen:
            seen.append(key)
            result.append(record)
    return result


def group_by_key(
    records: Iterable[Mapping[str, Any]],
) -> dict[RecordKey, list[dict[str, Any]]]:
    """Map each key to copies of all its records, in input order."""
    raise NotImplementedError
