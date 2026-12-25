# M02-E18 — Functional core, imperative shell

Companion files for the episode *Functional Core, Imperative Shell*: the three example scripts
shown on screen, the two modules the last one imports, the exercise starter and its correction.

## What is inside

| File | What it shows |
| --- | --- |
| `examples/ex10_core_and_shell.py` | A pure core, `daily_totals`, and the thin shell that reads the file and the clock. |
| `examples/ex11_export_script_naive.py` | Anti-pattern: the nightly export as first written, with a global, a hidden clock and I/O everywhere. |
| `examples/ex12_export_composed.py` | The designed export: a pure core, the command-line layer, and `main()` as composition root. |
| `examples/ingest_config.py` | The configuration module of the earlier episodes; imported by `ex12`. |
| `examples/atomic_sink.py` | The atomic file sink and the JSON Lines encoder of earlier episodes; imported by `ex12`. |
| `exercises/exercise_extract_pure_transform/starter.py` | The exercise: split an I/O-heavy daily report job into a pure core and a shell. |
| `solutions/exercise_extract_pure_transform/solution.py` | Its correction, as explained in the episode. |

## Requirements

Python 3.14. The scripts use only the standard library and make no network call. Keep the two
modules in the same folder as the examples.

## How to follow along

Run an example from the `examples` folder, for example `python ex12_export_composed.py`. A
comment such as `# -> True` shows what the line prints. Try the exercise in `starter.py`
before opening the solution.
