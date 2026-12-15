# M01-E03 — Classes are objects: namespaces, class and instance attributes

Companion files for the episode *Classes Are Objects: Namespaces, Class and Instance
Attributes*. They are the five example scripts shown on screen, so you can run them, change a
line and predict the result before you run it again.

## What is inside

| File | What it shows |
| --- | --- |
| `examples/ex01_class_object.py` | A class is an object: `type(IngestionStep)` is `type`, and the class can take a second name. |
| `examples/ex02_instance_dict.py` | An instance stores its attributes in its own `__dict__`; `vars()` shows where a value lives. |
| `examples/ex03_class_vs_instance.py` | Reading falls back to the class; assigning always writes to the instance. |
| `examples/ex04_shadowing.py` | An instance attribute shadows a class attribute; `del` reveals it again; data can hide a method. |
| `examples/ex05_shared_mutable_class_attr.py` | A list defined in the class body is shared by every instance; the fix creates it in `__init__`. |

## Requirements

Python 3.14. The scripts use only the standard library.

## How to follow along

Run a script from the `examples` folder, for example `python ex05_shared_mutable_class_attr.py`.
A comment such as `# -> ['order 17: negative amount']` shows what the line prints.

## Pause and predict

The three questions of the episode. Predict each answer before you read it.

1. `class A: x = 1`, then `a = A()`, `a.x = 2`, `del a.x`. What is `a.x`?
2. `class A: items = []`, then `A().items.append(1)`. What is `A.items`?
3. For a class attribute shared by every instance, which is safer: `TIMEOUTS = (5, 30)` or
   `TIMEOUTS = [5, 30]`?

Answers:

1. `1`. The assignment created an instance attribute that shadowed the class value; `del`
   removed it, so the lookup reaches the class again.
2. `[1]`. The append read `items` through the instance, found the class's list and mutated
   it. The instance never had a list of its own.
3. The tuple. A tuple cannot be mutated, so every instance can share it safely. A list could
   be changed through any instance, and every other instance would see the change.
