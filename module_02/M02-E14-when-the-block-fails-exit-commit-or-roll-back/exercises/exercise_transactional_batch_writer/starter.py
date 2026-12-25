"""A transactional BatchWriter (STARTER).

load_orders() commits every batch as soon as it is inserted: when a later
batch fails, the first ones stay in the table, and the next run loads them
again.

Your task: write BatchWriter, a context manager that makes the whole load one
transaction. The connection comes from sqlite3.connect() with its default
settings; it is borrowed, so BatchWriter never closes it.

- BatchWriter(conn, *, table, batch_size=500). The constructor raises
  ValueError for a batch_size smaller than 1. The whole table name must
  match [A-Za-z_][A-Za-z0-9_]* (re.fullmatch; otherwise ValueError), and
  it is then quoted with double quotes: SQL parameters cannot stand for a
  table name. Row values are always "?" parameters. Rows are tuples in
  the table's column order.
- __enter__ raises ValueError if conn.in_transaction is already true;
  otherwise it executes "BEGIN" and returns the writer.
- add(row) buffers the row and inserts the buffer with executemany() every
  batch_size rows, inside the transaction, without committing. add() outside
  the with block raises ValueError.
- __exit__: if the block raised, roll back and let that exception propagate.
  Otherwise insert the remaining rows and commit; if that fails, attempt a
  rollback and let the failure propagate. A failing rollback must not hide
  the failure being propagated. Never close the connection.
- written (read-only) counts only rows of transactions that committed.
"""

import sqlite3

Row = tuple[object, ...]


def load_orders(conn: sqlite3.Connection, rows: list[Row], *, table: str,
                batch_size: int = 500) -> int:
    if batch_size < 1:
        raise ValueError(f"batch_size must be at least 1, got {batch_size}")
    loaded = 0
    for start in range(0, len(rows), batch_size):
        batch = rows[start:start + batch_size]
        conn.executemany(f"INSERT INTO {table} VALUES (?, ?)", batch)
        conn.commit()                          # each batch is final at once
        loaded += len(batch)
    return loaded
