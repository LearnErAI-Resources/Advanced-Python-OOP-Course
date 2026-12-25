"""Translate at the boundary, and keep the original error as the cause."""

SOURCES = {"orders": "id,amount\n1,12.5\n"}


class IngestError(Exception):
    pass


class SourceError(IngestError):
    pass


def read_source(name: str) -> str:
    try:
        return SOURCES[name]
    except KeyError as error:                            # infrastructure detail
        raise SourceError(f"source {name!r} not found") from error


try:
    read_source("refunds")
except SourceError as error:
    print(error)                                         # -> source 'refunds' not found
    print(type(error.__cause__).__name__, error.__cause__)   # -> KeyError 'refunds'
