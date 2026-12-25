"""except Exception hides bugs along with bad data (anti-pattern), then the narrow fix."""

ROWS = [{"id": "1", "amount": "12.5"}, {"id": "2", "amount": "abc"}]


def to_record(row: dict[str, str]) -> dict[str, float]:
    return {"id": int(row["id"]), "amount": float(row["amout"])}   # a typo: a bug


def load_lenient(rows: list[dict[str, str]]) -> list[dict[str, float]]:
    records = []
    for row in rows:
        try:
            records.append(to_record(row))
        except Exception:                        # bad data and bugs look the same
            continue
    return records


def load_narrow(rows: list[dict[str, str]]) -> list[dict[str, float]]:
    records = []
    for row in rows:
        try:
            records.append(to_record(row))
        except ValueError:                       # only what bad data raises
            continue
    return records


print(load_lenient(ROWS))                        # -> []
try:
    load_narrow(ROWS)
except KeyError as error:
    print("bug found:", error)                   # -> bug found: 'amout'
