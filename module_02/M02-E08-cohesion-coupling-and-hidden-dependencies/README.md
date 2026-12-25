# M02-E08 — Cohesion, coupling and hidden dependencies

Companion files for the episode *Cohesion, Coupling and Hidden Dependencies*: the seven example
scripts shown on screen.

## What is inside

| File | What it shows |
| --- | --- |
| `examples/ex01_report_three_reasons.py` | Anti-pattern: one report class with three reasons to change. |
| `examples/ex02_one_reason_each.py` | The same report split where the reasons differ: one function per reason. |
| `examples/ex03_imputer_if_chain.py` | Anti-pattern: every new fill strategy means one more branch in the class. |
| `examples/ex04_imputer_strategies.py` | The fill rule passed in as a function; a name-to-function table at the edge. |
| `examples/ex05_hidden_clock.py` | The clock read inside a function, then the time passed as a parameter. |
| `examples/ex06_hidden_randomness.py` | The shared global random generator, then a `random.Random` passed in. |
| `examples/ex07_hidden_global_and_construction.py` | A module global and an object built inside a method, then both received. |

## Requirements

Python 3.14. The scripts use only the standard library.

## How to follow along

Run an example from the `examples` folder, for example `python ex05_hidden_clock.py`. A comment
such as `# -> True` shows what the line prints.
