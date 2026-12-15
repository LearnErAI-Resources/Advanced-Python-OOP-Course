# M01-E07 — End of life: __del__, weakref.finalize and a leak-free reader

Companion files for the episode *End of Life: `__del__`, `weakref.finalize` and a Leak-Free
Reader*: the four example scripts shown on screen with the small CSV two of them read, the
exercise with the code to start from, and its correction.

## What is inside

| File | What it shows |
| --- | --- |
| `examples/ex07_del_pitfalls.py` | `del` removes a name, not the object; `__del__` runs when CPython frees it, and a cycle waits for the collector. |
| `examples/ex08_weakref_finalize.py` | `weakref.finalize`: a cleanup that runs at most once, on `close()`, on collection, or at exit. |
| `examples/ex09_reader_naive.py` | A reader that opens its file in `__init__` and leaks it when a row is invalid. |
| `examples/ex10_reader_fixed.py` | `OrderBatch` validates rows; `read_orders` opens and closes the file with `with`. |
| `examples/orders_sample.csv` | The three orders read by `ex09` and `ex10` (one has a negative amount). |
| `exercises/exercise_temp_workspace/starter.py` | The code the exercise starts from. |
| `solutions/exercise_temp_workspace/solution.py` | The correction shown in the episode. |

## Requirements

Python 3.14. The scripts use only the standard library. Freeing an object as soon as its
reference count drops to zero is CPython behavior; other interpreters may free it later.

## How to follow along

Run an example from the `examples` folder, for example `python ex08_weakref_finalize.py`. A
comment such as `# -> drop staging_1` shows what the line prints. Notes:

- `ex07_del_pitfalls.py` disables the cycle collector only to make the demo deterministic. The
  order of finalization inside a cycle is not specified.
- `ex08_weakref_finalize.py` also prints `drop staging_3` after `end of script`: the finalizer
  of the table still alive runs at interpreter exit.
- To see the file leak of `ex09_reader_naive.py`, run it in Python's development mode,
  `python -X dev ex09_reader_naive.py`, or with `python -W error::ResourceWarning`: Python then
  reports the unclosed file as a `ResourceWarning`.

## Pause and predict

The question of the episode. Predict the answer before you read it.

`class Reader:` whose `__init__` registers `weakref.finalize(self, self.close)`. Why is this a
bug?

Answer: the bound method `self.close` references `self`, and the finalizer keeps the bound
method alive. So a forgotten `Reader` is not collected while the program runs, and its cleanup
waits for interpreter exit.

## Exercise — a self-cleaning TempWorkspace

A pipeline step needs a scratch folder for its intermediate files. `TempWorkspace` owns the
folder, and `open_workspace(prefix)` creates it. The folder must disappear, even when someone
forgets to clean up. Rewrite `TempWorkspace` in `exercises/exercise_temp_workspace/starter.py`
so that:

- `open_workspace(prefix)` creates an empty scratch folder and wraps it (already correct).
- `close()` removes the folder and everything in it; `is_closed()` is then `True`.
- A second `close()` does nothing.
- A forgotten workspace is removed when it is collected, or at the latest at normal
  interpreter exit.
- No `__del__`, and a cleanup that never references the workspace itself.

Hint: `weakref.finalize` can call `shutil.rmtree` with the path as its argument, and calling
the finalizer yourself runs the callback at most once.

## Solution

`solutions/exercise_temp_workspace/solution.py` holds the correction shown in the episode. Try
the exercise first: the solution is there to compare your reasoning, not to replace it.
