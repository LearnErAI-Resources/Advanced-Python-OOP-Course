# M02-E21 — From god class to components

Companion files for the episode *From God Class to Components*: the five example scripts shown
on screen and the legacy importer one of them imports, the exercise starter with its frozen
reference and harness, and the correction.

## What is inside

| File | What it shows |
| --- | --- |
| `examples/ex08_feature_envy.py` | Feature envy: a method that works on another object's data, and Move Function. |
| `examples/ex07_primitive_obsession.py` | Primitive obsession: money as float, a reject as a tuple; Decimal and a domain error. |
| `examples/ex06_flag_argument.py` | A boolean flag parameter, removed by two entry points or a collaborator chosen once. |
| `examples/ex09_inheritance_for_reuse.py` | Anti-pattern: the importer inherits helpers only to borrow them; plain functions instead. |
| `examples/ex10_singleton_to_config.py` | A singleton with getters replaced by a frozen configuration passed as an argument. |
| `examples/legacy_ingest.py` | The legacy importer of the earlier episodes; imported by `ex09`. |
| `exercises/exercise_components_with_domain_errors/starter.py` | The exercise: split the importer into reader, validator and sink components with domain errors. |
| `exercises/exercise_components_with_domain_errors/legacy.py` | The frozen legacy importer the exercise compares with. |
| `exercises/exercise_components_with_domain_errors/harness.py` | The characterization harness, given. |
| `solutions/exercise_components_with_domain_errors/solution.py` | Its correction, as explained in the episode. |

## Requirements

Python 3.14. The scripts use only the standard library and make no network call. Keep the
legacy importer in the same folder as the files that use it.

## How to follow along

Run an example from the `examples` folder, for example `python ex07_primitive_obsession.py`.
A comment such as `# -> True` shows what the line prints. Try the exercise in `starter.py`
before opening the solution.
