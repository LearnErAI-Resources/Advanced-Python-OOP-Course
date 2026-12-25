# M02-E14 — When the block fails: __exit__, commit or roll back

Companion files for the episode *When the Block Fails: __exit__, Commit or Roll Back*: the four
example scripts shown on screen, the exercise starter and its correction.

## What is inside

| File | What it shows |
| --- | --- |
| `examples/ex04_exit_sees_the_error.py` | What `__exit__` receives on success and on failure, and what happens when `__exit__` itself raises. |
| `examples/ex05_return_true.py` | Anti-pattern: `return True` in `__exit__` hides a bug; then `return None` lets it surface. |
| `examples/ex06_sqlite_transaction.py` | `with conn` commits or rolls back, but does not close; `closing` closes. |
| `examples/ex07_forgot_finally.py` | Anti-pattern: cleanup after a bare `yield` is skipped; then `try/finally` and `try/except/else`. |
| `exercises/exercise_transactional_batch_writer/starter.py` | The exercise: a `BatchWriter` that commits one transaction per block, or rolls it back. |
| `solutions/exercise_transactional_batch_writer/solution.py` | Its correction, as explained in the episode. |

## Requirements

Python 3.14. The scripts use only the standard library; the SQLite example uses an in-memory
database.

## How to follow along

Run an example from the `examples` folder, for example `python ex06_sqlite_transaction.py`. A
comment such as `# -> True` shows what the line prints. Try the exercise in `starter.py`
before opening the solution.
