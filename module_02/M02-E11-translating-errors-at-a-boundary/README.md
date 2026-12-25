# M02-E11 — Translating errors at a boundary

Companion files for the episode *Translating Errors at a Boundary*: the four example scripts
shown on screen, the exercise starter and its correction.

## What is inside

| File | What it shows |
| --- | --- |
| `examples/ex05_raise_from.py` | A `KeyError` translated into a `SourceError` with `raise ... from`; the cause is kept. |
| `examples/ex06_context_and_notes.py` | The implicit context, `from None`, and `add_note()` for context without translating. |
| `examples/ex07_report_once.py` | Business code raises; one boundary catches the root, decides and reports once. |
| `examples/ex08_swallowed_bug.py` | Anti-pattern: `except Exception` swallows a bug; then a narrow `except ValueError`. |
| `exercises/exercise_ingest_hierarchy_with_chaining/starter.py` | The exercise: an ingest hierarchy, translations with `from` and a note. |
| `solutions/exercise_ingest_hierarchy_with_chaining/solution.py` | Its correction, as explained in the episode. |

## Requirements

Python 3.14. The scripts use only the standard library.

## How to follow along

Run an example from the `examples` folder, for example `python ex05_raise_from.py`. A comment
such as `# -> True` shows what the line prints. Try the exercise in `starter.py` before
opening the solution.
