# M02-E19 — Characterization tests: pin what legacy code does

Companion files for the episode *Characterization Tests: Pin What Legacy Code Does*: the three
example scripts and the legacy importer shown on screen, and the snapshot harness the examples
import.

## What is inside

| File | What it shows |
| --- | --- |
| `examples/legacy_ingest.py` | The legacy nightly importer: a singleton `Settings`, shared helpers and one large `IngestManager`. |
| `examples/ex01_snapshot_legacy.py` | The first characterization test: three orders, every channel pinned, `2.675` written as `2.67`. |
| `examples/ex02_mutant_caught.py` | The harness notices a one-word change in a copy of the importer. |
| `examples/ex03_hidden_state.py` | The singleton keeps the first value it read until it is reset. |
| `examples/snapshot_harness.py` | The harness: one frozen snapshot per run, a folder per run, the environment and the singleton neutralized; imported by `ex01` and `ex02`. |

## Requirements

Python 3.14. The scripts use only the standard library and make no network call. Keep all the
files in the same folder.

## How to follow along

Run an example from the `examples` folder, for example `python ex01_snapshot_legacy.py`. A
comment such as `# -> 1 None` shows what the line prints.
