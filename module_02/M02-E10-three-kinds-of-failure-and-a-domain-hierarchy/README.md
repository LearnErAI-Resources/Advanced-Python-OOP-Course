# M02-E10 — Three kinds of failure and a domain hierarchy

Companion files for the episode *Three Kinds of Failure and a Domain Hierarchy*: the four
example scripts shown on screen.

## What is inside

| File | What it shows |
| --- | --- |
| `examples/ex01_three_kinds.py` | A bug, invalid input and an expected operational failure, each with the exception it raises. |
| `examples/ex02_too_broad_valueerror.py` | A broad `except ValueError` that also hides a format change, then a try block around one operation. |
| `examples/ex03_ingest_hierarchy.py` | A small domain hierarchy: `IngestError`, `SourceError` and `RecordError`, with data in attributes. |
| `examples/ex04_compatible_subclass.py` | `RecordError` that is also a `ValueError`, so callers written before it keep working. |

## Requirements

Python 3.14. The scripts use only the standard library.

## How to follow along

Run an example from the `examples` folder, for example `python ex03_ingest_hierarchy.py`. A
comment such as `# -> True` shows what the line prints.
