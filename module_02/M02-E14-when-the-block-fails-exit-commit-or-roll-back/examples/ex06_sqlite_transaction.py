"""`with conn` is a transaction, not a close; `closing` closes."""

import sqlite3
from contextlib import closing

with closing(sqlite3.connect(":memory:")) as conn:      # closing: releases the connection
    conn.execute("CREATE TABLE orders (id INTEGER, amount REAL)")
    with conn:                                          # commits on success
        conn.execute("INSERT INTO orders VALUES (1, 12.5)")
    try:
        with conn:                                      # rolls back on error
            conn.execute("INSERT INTO orders VALUES (2, 3.0)")
            raise ValueError("bad batch")
    except ValueError:
        pass
    print(conn.execute("SELECT count(*) FROM orders").fetchone()[0])   # -> 1
    print(conn.in_transaction)                          # -> False

try:
    conn.execute("SELECT 1")
except sqlite3.ProgrammingError as error:
    print(error)                                        # -> Cannot operate on a closed database.
