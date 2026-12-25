"""An IngestError hierarchy with chaining (STARTER).

read_source() and parse_order() let low-level errors escape: KeyError and
ValueError. Callers cannot tell a bad source from a bad record,
and they lose the original error when they wrap it themselves.

Your task:

- IngestError(Exception): the root of ingest failures.
- SourceError(IngestError): attribute source; str() is "source 'x' unavailable".
- RecordError(IngestError, ValueError): attributes line and reason; str() is
  "line 3: missing amount". ValueError is a base only for compatibility:
  existing callers catch ValueError.
- read_source(sources, name) raises SourceError from the KeyError.
- parse_order(line, text) parses "id,amount" into {"id": int, "amount": float}:
  - more than two fields raises RecordError(line, "expected 2 fields, got 3")
    (with the actual count), without a cause;
  - a missing or empty field raises RecordError(line, "missing id") or
    RecordError(line, "missing amount"), without a cause;
  - a field that is not a number raises RecordError(line, "id is not a number")
    or RecordError(line, "amount is not a number"), from the ValueError.
- read_and_parse(sources, name) reads a source (first line: header) and
  parses each data line, numbered from 2. A RecordError gets the note
  "in source 'x'" before it propagates.
"""

Order = dict[str, int | float]


def read_source(sources: dict[str, str], name: str) -> str:
    return sources[name]


def parse_order(line: int, text: str) -> Order:
    order_id, amount = text.split(",")
    return {"id": int(order_id), "amount": float(amount)}


def read_and_parse(sources: dict[str, str], name: str) -> list[Order]:
    lines = read_source(sources, name).strip().splitlines()[1:]
    return [parse_order(number, text) for number, text in enumerate(lines, start=2)]
