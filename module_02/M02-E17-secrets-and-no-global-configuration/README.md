# M02-E17 — Secrets and no global configuration

Companion files for the episode *Secrets and No Global Configuration*: the four example scripts
shown on screen, the configuration module two of them import, the exercise starter and its
correction.

## What is inside

| File | What it shows |
| --- | --- |
| `examples/ex06_secret_leaks.py` | Anti-pattern: a plain-string key leaks through repr, an f-string, `asdict` and a validation message. |
| `examples/ex07_secret_masked.py` | The same paths with `Secret`: masked everywhere, revealed in one place; `field(repr=False)` is not enough. |
| `examples/ex08_global_config.py` | Anti-pattern: a configuration loaded at import, and tests that must patch it. |
| `examples/ex09_injected_sections.py` | The composition root loads the configuration once and passes each component its section. |
| `examples/ingest_config.py` | The configuration module, with the `Secret` value class; imported by `ex07` and `ex09`. |
| `exercises/exercise_provider_config_secret/starter.py` | The exercise: a provider configuration that never prints its API key. |
| `solutions/exercise_provider_config_secret/solution.py` | Its correction, as explained in the episode. |

## Requirements

Python 3.14. The scripts use only the standard library. Every key in these files is fake. Keep
`ingest_config.py` in the same folder as the examples.

## How to follow along

Run an example from the `examples` folder, for example `python ex07_secret_masked.py`. A
comment such as `# -> True` shows what the line prints. Try the exercise in `starter.py`
before opening the solution.
