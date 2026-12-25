# M02-E13 — Resources, ownership and the with statement

Companion files for the episode *Resources, Ownership and the with Statement*: the three
example scripts shown on screen.

## What is inside

| File | What it shows |
| --- | --- |
| `examples/ex01_cleanup_skipped.py` | Cleanup written as the last line is skipped by an exception; a `with` statement is not. |
| `examples/ex02_with_expanded.py` | What `with` calls, in which order, and what `as` receives; then the statement as an expansion. |
| `examples/ex03_acquire_in_init.py` | Anti-pattern: a manager that acquires in `__init__` leaks; one that acquires in `__enter__` does not. |

## Requirements

Python 3.14. The scripts use only the standard library. The first example writes a small file
in a temporary folder that it removes itself.

## How to follow along

Run an example from the `examples` folder, for example `python ex02_with_expanded.py`. A
comment such as `# -> True` shows what the line prints.
