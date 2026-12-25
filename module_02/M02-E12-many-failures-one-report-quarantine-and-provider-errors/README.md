# M02-E12 — Many failures, one report: quarantine and provider errors

Companion files for the episode *Many Failures, One Report: Quarantine and Provider Errors*:
the three example scripts shown on screen, the exercise starter and its correction.

## What is inside

| File | What it shows |
| --- | --- |
| `examples/ex09_exception_group.py` | Every failure of a batch raised at once in an `ExceptionGroup`; `except*` handles one kind. |
| `examples/ex10_nightly_silent.py` | Anti-pattern: a nightly run where every failure looks the same. |
| `examples/ex11_nightly_designed.py` | The same run with designed errors: translated once, caught once, reported once; a bug is not set aside. |
| `exercises/exercise_provider_errors/starter.py` | The exercise: provider errors for a small LLM agent, a pure status mapping and translations at the edges. |
| `solutions/exercise_provider_errors/solution.py` | Its correction, as explained in the episode. |

## Requirements

Python 3.14. The scripts use only the standard library. The exercise files only define the
agent and its errors: running them makes no network call.

## How to follow along

Run an example from the `examples` folder, for example `python ex09_exception_group.py`. A
comment such as `# -> True` shows what the line prints. Try the exercise in `starter.py`
before opening the solution.
