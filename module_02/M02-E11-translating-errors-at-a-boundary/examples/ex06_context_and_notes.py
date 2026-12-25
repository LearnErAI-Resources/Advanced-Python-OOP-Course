"""Implicit context, a cause hidden on purpose, and a note added on the way up."""

from collections.abc import Callable

SOURCES = {"orders": "id,amount\n1,12.5\n"}


class SourceError(Exception):
    pass


def implicit(name: str) -> str:
    try:
        return SOURCES[name]
    except KeyError:
        raise SourceError(f"source {name!r} not found")  # noqa: B904  (no from)


def hidden(name: str) -> str:
    try:
        return SOURCES[name]
    except KeyError:
        raise SourceError(f"source {name!r} not found") from None  # the KeyError is noise


def chain_of(read: Callable[[str], str]) -> tuple[str, bool]:
    try:
        read("refunds")
    except SourceError as error:
        return type(error.__context__).__name__, error.__suppress_context__
    return "no error", False


print(chain_of(implicit))                 # -> ('KeyError', False)
print(chain_of(hidden))                   # -> ('KeyError', True)

try:
    try:
        hidden("refunds")
    except SourceError as error:
        error.add_note("while loading batch 2026-11-01")   # same type, more context
        raise
except SourceError as error:
    print(error.__notes__)                # -> ['while loading batch 2026-11-01']
