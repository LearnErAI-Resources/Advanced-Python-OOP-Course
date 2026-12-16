# M01-E08 — Bound methods and alternative constructors with @classmethod

Companion files for the episode *Bound Methods and Alternative Constructors with
`@classmethod`*. They are the four example scripts shown on screen, so you can run them, change
a line and predict the result before you run it again.

## What is inside

| File | What it shows |
| --- | --- |
| `examples/ex01_bound_methods.py` | `obj.method` is a bound method that carries `obj`; each access builds a new one (`is` is `False`, `==` is `True`). |
| `examples/ex02_alternative_constructors.py` | One simple `__init__` and named `@classmethod` constructors: `from_file`, `from_counts`. |
| `examples/ex03_subclass_friendly.py` | A constructor that writes the class name loses the subclass; `cls(...)` keeps it. |
| `examples/ex04_static_vs_function.py` | A module function by default; a `@staticmethod` for a step that subclasses may override. |

## Requirements

Python 3.14. The scripts use only the standard library. `ex03_subclass_friendly.py` names its
own class in an annotation inside the class body, which works without quotes since Python 3.14.

## How to follow along

Run a script from the `examples` folder, for example `python ex03_subclass_friendly.py`. A
comment such as `# -> CoverageVocabulary` shows what the line prints.

## Pause and predict

The three questions of the episode. Predict each answer before you read it.

1. `class Job:` with `def run(self): ...`, then `obj = Job()` and `m = obj.run`. What are
   `m.__self__` and `m.__func__`?
2. `Base` has a class method `from_dict(cls, d)` that ends with `return Base(**d)`, and `Sub`
   inherits from `Base`. What is `type(Sub.from_dict(d))`?
3. A helper `clean(text)` never uses `self` or `cls`, and another class needs it too. Where
   should it go?

Answers:

1. `obj`, and the function stored in the class, the same object as `Job.run`.
2. `Base`. The class name ignores `cls`, so the subclass is lost.
3. In a module function, not in a static method: it needs neither the instance nor the class,
   and other code can import it from the module.
