# M02-E01 — Properties instead of getters and setters

Companion files for the episode *Properties Instead of Getters and Setters*: the six example
scripts shown on screen.

## What is inside

| File | What it shows |
| --- | --- |
| `examples/ex01_naming_levels.py` | Public, `_internal` and `__mangled` names: what each one looks like from outside the class. |
| `examples/ex02_mangling_in_subclasses.py` | A subclass cannot reach its base class's `__position` by its short name. |
| `examples/ex03_getters_setters.py` | Anti-pattern: Java-style get and set methods that add no rule. |
| `examples/ex04_properties.py` | The three kinds of property: read-only, validated by a setter, computed. |
| `examples/ex05_setter_recursion.py` | Anti-pattern: a property that uses its own name calls itself until `RecursionError`. |
| `examples/ex06_cached_property.py` | `functools.cached_property` computes once, then stores the value on the instance. |

## Requirements

Python 3.14. The scripts use only the standard library.

## How to follow along

Run an example from the `examples` folder, for example `python ex04_properties.py`. A comment
such as `# -> 0.0 True` shows what the line prints.

The end of `ex06_cached_property.py` goes slightly further than the video: it clears the cached
value with `del`, then replaces it by assignment, which `cached_property` allows.

## Pause and predict

The question of the episode. Predict what each line gives before you read the answer.

```python
class Job:
    def __init__(self) -> None:
        self.__retries = 3

job = Job()
job.__retries        # (1) outside the class
job._Job__retries    # (2)
```

Answers:

1. An `AttributeError`. Inside the class, the name was rewritten to `_Job__retries`, so the short
   name does not exist on the object.
2. `3`. The mangled name stays reachable: mangling avoids clashes, it does not hide anything.
