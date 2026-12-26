"""A boolean flag parameter (anti-pattern), then two functions that say what they do."""

import json

ROWS = [{"order_id": "o1", "amount_eur": "12.50"}]


def export(rows: list[dict[str, str]], as_csv: bool = False) -> str:
    """Anti-pattern: one function, two behaviors chosen by a flag."""
    if as_csv:
        return "\n".join(",".join(row.values()) for row in rows)
    return "\n".join(json.dumps(row) for row in rows)


print(export(ROWS, True))                        # -> o1,12.50


def export_csv(rows: list[dict[str, str]]) -> str:
    return "\n".join(",".join(row.values()) for row in rows)


def export_json_lines(rows: list[dict[str, str]]) -> str:
    return "\n".join(json.dumps(row) for row in rows)


print(export_csv(ROWS))                          # -> o1,12.50
print(export_json_lines(ROWS))                   # -> {"order_id": "o1", "amount_eur": "12.50"}
