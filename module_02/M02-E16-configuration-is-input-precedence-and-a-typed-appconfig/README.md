# M02-E16 — Configuration is input: precedence and a typed AppConfig

Companion files for the episode *Configuration Is Input: Precedence and a Typed AppConfig*: the
five example scripts shown on screen and the configuration module they import.

## What is inside

| File | What it shows |
| --- | --- |
| `examples/ex01_scattered_getenv.py` | Anti-pattern: a setting read deep in business code, with a silent default. |
| `examples/ex02_layers.py` | Defaults, a TOML file, the environment and the command line, merged key by key. |
| `examples/ex03_tomllib.py` | `tomllib`: typed values from a TOML document, and a syntax error with its position. |
| `examples/ex04_app_config.py` | One frozen `AppConfig` made of sections; a variant through `copy.replace()`. |
| `examples/ex05_config_errors.py` | A syntax error is reported alone; every other problem is reported together. |
| `examples/ingest_config.py` | The configuration module: sections, `ENV_VARS`, `ConfigError` and `load_app_config`. |

## Requirements

Python 3.14. The scripts use only the standard library. Keep `ingest_config.py` in the same
folder as the examples: `ex04` and `ex05` import it.

## How to follow along

Run an example from the `examples` folder, for example `python ex05_config_errors.py`. A
comment such as `# -> True` shows what the line prints.
