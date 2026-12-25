"""A transactional BatchWriter (reference solution)."""

import re
import sqlite3
from contextlib import suppress
from types import TracebackType
from typing import Self

Row = tuple[object, ...]

# [start:core]
TABLE_NAME = re.compile(r"[A-Za-z_][A-Za-z0-9_]*")


class BatchWriter:
    """Inserts rows in batches inside one transaction: all of them or none.

    The connection is borrowed: the writer never closes it.
    """

    def __init__(self, conn: sqlite3.Connection, *, table: str,
                 batch_size: int = 500) -> None:
        if not TABLE_NAME.fullmatch(table):
            raise ValueError(f"invalid table name: {table!r}")
        if batch_size < 1:
            raise ValueError(f"batch_size must be at least 1, got {batch_size}")
        self._conn = conn
        self._table = f'"{table}"'             # validated, then quoted
        self._batch_size = batch_size
        self._pending: list[Row] = []          # buffered, not yet in the database
        self._staged = 0                       # flushed in this transaction
        self._open = False
        self._written = 0

    @property
    def written(self) -> int:
        """Rows of transactions that committed successfully."""
        return self._written

    def __enter__(self) -> Self:
        if self._conn.in_transaction:
            raise ValueError("the connection already has an open transaction")
        self._conn.execute("BEGIN")
        self._pending, self._staged, self._open = [], 0, True
        return self

    def add(self, row: Row) -> None:
        if not self._open:
            raise ValueError("add() is only allowed inside the with block")
        self._pending.append(row)
        if len(self._pending) >= self._batch_size:
            self._flush()

    def _flush(self) -> None:
        if not self._pending:
            return
        marks = ", ".join("?" * len(self._pending[0]))
        self._conn.executemany(f"INSERT INTO {self._table} VALUES ({marks})",
                               self._pending)       # values are parameters
        self._staged += len(self._pending)
        self._pending = []                     # flushed, still not committed

    def __exit__(self, exc_type: type[BaseException] | None,
                 exc: BaseException | None, tb: TracebackType | None) -> None:
        self._open = False
        if exc_type is not None:
            self._rollback()                   # the body's exception propagates
            return
        try:
            self._flush()
            self._conn.commit()
        except BaseException:
            self._rollback()
            raise                              # the flush or commit failure
        self._written += self._staged          # counted only once committed

    def _rollback(self) -> None:
        self._pending, self._staged = [], 0
        with suppress(sqlite3.Error):          # never masks the failure in flight
            self._conn.rollback()
# [end:core]
