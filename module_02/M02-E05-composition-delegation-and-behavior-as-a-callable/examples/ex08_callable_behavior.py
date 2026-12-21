"""The varying behavior is passed in as a callable: one class, any number of variants."""

from collections.abc import Callable, Iterable


class Deduplicator:
    def __init__(self, key: Callable[[dict[str, str]], str]) -> None:
        self._key = key                      # the behavior is a collaborator

    def unique(self, records: Iterable[dict[str, str]]) -> list[dict[str, str]]:
        seen: set[str] = set()
        result = []
        for record in records:
            if (key := self._key(record)) not in seen:
                seen.add(key)
                result.append(record)
        return result


def email_key(record: dict[str, str]) -> str:
    return record["email"].strip().lower()


rows = [{"email": "Ada@example.com", "country": "FR"}, {"email": "ada@example.com", "country": "DE"}]
print(len(Deduplicator(email_key).unique(rows)))                      # -> 1
print(len(Deduplicator(lambda r: email_key(r) + r["country"]).unique(rows)))  # -> 2
