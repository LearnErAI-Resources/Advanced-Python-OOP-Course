# M02-E22 — Workshop: ingest v2, and Module 2 wrap-up

Companion files for the episode *Workshop: ingest v2, and Module 2 Wrap-Up*: the exercise
starter shown on screen, with the frozen legacy importer and the characterization harness it is
checked against, and the correction.

## What is inside

| File | What it shows |
| --- | --- |
| `exercises/exercise_typed_configuration_and_managed_resources/starter.py` | The exercise: replace the singleton, the open-in-constructor files, the dry-run flag and the broad except. |
| `exercises/exercise_typed_configuration_and_managed_resources/legacy.py` | The frozen legacy importer the exercise compares with. |
| `exercises/exercise_typed_configuration_and_managed_resources/harness.py` | The characterization harness, given. |
| `solutions/exercise_typed_configuration_and_managed_resources/solution.py` | Its correction, ingest v2, as explained in the episode. |

## Requirements

Python 3.14. The scripts use only the standard library and make no network call. Keep the
legacy importer and the harness in the same folder as the starter.

## How to follow along

Read the task at the top of `starter.py` and try it before opening the solution. The solution
runs from the command line: give it the source file with the `INGEST_SOURCE_PATH` environment
variable, or a TOML file with `--config`; add `--strict` to stop at the first refused record.
