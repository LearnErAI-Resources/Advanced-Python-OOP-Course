# M02-E06 — Multiple inheritance: the MRO and cooperative super()

Companion files for the episode *Multiple Inheritance: the MRO and Cooperative super()*: the eight
example scripts shown on screen.

## What is inside

| File | What it shows |
| --- | --- |
| `examples/ex01_mro_basics.py` | With several bases, Python searches the classes of `__mro__` in order; the first match wins. |
| `examples/ex02_diamond_mro.py` | A diamond: the shared parent appears once, after both of its subclasses. |
| `examples/ex03_inconsistent_mro.py` | When no consistent order exists, the class statement raises `TypeError`. |
| `examples/ex04_super_follows_mro.py` | `super()` calls the next class in the MRO of the object's class, which can be a sibling. |
| `examples/ex05_explicit_base_calls.py` | Anti-pattern: each base called by name, so the shared base runs twice. |
| `examples/ex06_cooperative_init.py` | A cooperative `__init__`: keyword arguments, `**kwargs` passed on, a root class that ends the chain. |
| `examples/ex07_broken_chain.py` | One class that forgets `super()` silently cuts the chain. |
| `examples/clean_init_pause.py` | The diamond of the pause-and-predict question, with a cooperative `__init__` in every class. |

## Requirements

Python 3.14. The scripts use only the standard library.

## How to follow along

Run an example from the `examples` folder, for example `python ex04_super_follows_mro.py`. A
comment such as `# -> ['Validate', 'Step']` shows what the line prints.

The second half of `ex03_inconsistent_mro.py` goes slightly further than the video: two parent
classes that list the same bases in opposite orders cannot be combined either.

## Pause and predict

The question of the episode. Predict the answer before you read it. The code is
`examples/clean_init_pause.py`: `Step` is the root and takes `name`; `Validate` takes `rules`,
`Deduplicate` takes `key`, and each one passes the rest on with `**kwargs`.

```python
class Clean(Validate, Deduplicate):
    pass

clean = Clean(name="orders", rules=["id is required"], key="email")
# Validate.__init__ calls super().__init__(**kwargs): which __init__ runs next?
```

Answer: `Deduplicate`'s. `super()` follows the MRO of the object's class, and in the MRO of
`Clean`, the next class after `Validate` that defines `__init__` is the sibling, `Deduplicate`.
On a plain `Validate` object, the same line calls `Step.__init__`, which does not take `key` and
raises `TypeError`.
