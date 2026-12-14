# M01-E01 — Objects, identity and names: what assignment really does

Companion files for the episode *Objects, Identity and Names: What Assignment Really Does*.
They are the six example scripts shown on screen, so you can run them, change a line and
predict the result before you run it again.

## What is inside

| File | What it shows |
| --- | --- |
| `examples/ex01_identity_type_value.py` | Every object has an identity, a type and a value; `latest = scores` gives one list a second name. |
| `examples/ex02_is_vs_eq.py` | `==` compares values, `is` compares identities; `x is None`. |
| `examples/ex03_sentinel.py` | A private `object()` sentinel tells "missing" apart from "explicitly None". |
| `examples/ex04_aliasing.py` | Mutation is seen through every name; rebinding moves one name only; strings are immutable. |
| `examples/ex05_iadd.py` | `+=` extends a list in place but builds a new tuple. |
| `examples/ex06_list_of_lists.py` | `[[]] * 3` repeats one inner list; a comprehension builds three. |

## Requirements

Python 3.14. The scripts use only the standard library.

## How to follow along

Run a script from the `examples` folder, for example `python ex04_aliasing.py`. A comment
such as `# -> ['new', 'vip']` shows what the line prints.

## Pause and predict

The three questions of the episode. Predict each answer before you read it.

1. `a = [1]`, then `b = a`, then `a = a + [2]`. What is `b`?
2. `t = ([],)`, then `t[0].append(1)`. What is `t`, and does the second line raise an error?
3. `grid = [[0] * 3] * 2`, then `grid[0][0] = 9`. What is `grid`?

Answers:

1. `[1]`. `a + [2]` builds a new list and rebinds `a`; `b` still refers to the original list.
   With `a += [2]`, the shared list would have been extended in place, and `b` would show it.
2. `([1],)`, with no error. The tuple still holds the same list; that list is mutable.
3. `[[9, 0, 0], [9, 0, 0]]`. The outer `* 2` repeated one row, so both rows are the same list.
   The inner `[0] * 3` is harmless: integers are immutable.
