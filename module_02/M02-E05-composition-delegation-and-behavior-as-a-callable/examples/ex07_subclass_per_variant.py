"""One subclass per variant of a single method (anti-pattern)."""

from collections.abc import Iterable
from typing import override


class Deduplicator:
    def key(self, record: dict[str, str]) -> str:
        raise NotImplementedError

    def unique(self, records: Iterable[dict[str, str]]) -> list[dict[str, str]]:
        seen: set[str] = set()
        result = []
        for record in records:
            if (key := self.key(record)) not in seen:
                seen.add(key)
                result.append(record)
        return result


class EmailDeduplicator(Deduplicator):
    @override
    def key(self, record: dict[str, str]) -> str:
        return record["email"].strip().lower()


class PhoneDeduplicator(Deduplicator):
    @override
    def key(self, record: dict[str, str]) -> str:
        return "".join(ch for ch in record["phone"] if ch.isdigit())


rows = [{"email": "Ada@example.com", "phone": "06 12"}, {"email": "ada@example.com", "phone": "0612"}]
print(len(EmailDeduplicator().unique(rows)), len(PhoneDeduplicator().unique(rows)))  # -> 1 1
