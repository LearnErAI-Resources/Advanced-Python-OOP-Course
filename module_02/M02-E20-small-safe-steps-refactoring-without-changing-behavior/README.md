# M02-E20 — Small safe steps: refactoring without changing behavior

Companion files for the episode *Small Safe Steps: Refactoring Without Changing Behavior*: the
four example scripts shown on screen and the legacy importer they call, the exercise starter
with its frozen reference, and the correction.

## What is inside

| File | What it shows |
| --- | --- |
| `examples/ex11_error_boundary.py` | A blanket error boundary hides a bug; a boundary that names expected trouble lets it through. |
| `examples/ex12_nan_minimum.py` | A NaN minimum: a difference no pinned input reveals. |
| `examples/ex04_extract_function.py` | Extract Function, checked against the original method: every sample equal. |
| `examples/ex05_while_im_here.py` | Anti-pattern: the same extraction plus a rounding fix in one step; the comparison turns red. |
| `examples/legacy_ingest.py` | The legacy importer of the previous episode; imported by `ex04` and `ex05`. |
| `exercises/exercise_characterization_and_safe_steps/starter.py` | The exercise: write the characterization harness, then take three safe steps. |
| `exercises/exercise_characterization_and_safe_steps/legacy.py` | The frozen legacy importer the exercise compares with. |
| `solutions/exercise_characterization_and_safe_steps/solution.py` | Its correction, as explained in the episode. |

## Requirements

Python 3.14. The scripts use only the standard library and make no network call. Keep the
legacy importer in the same folder as the files that use it.

## How to follow along

Run an example from the `examples` folder, for example `python ex04_extract_function.py`. A
comment such as `# -> [True, True, True, True]` shows what the line prints. Try the exercise in
`starter.py` before opening the solution.
