# M01-E20 — copy.replace(), NamedTuple, TypedDict and Pydantic at the boundary

Companion files for the episode *copy.replace(), NamedTuple, TypedDict and Pydantic at the
Boundary*: the three example scripts shown on screen, the code the exercise starts from, and
its correction.

## What is inside

| File | What it shows |
| --- | --- |
| `examples/ex05_replace.py` | `copy.replace()` derives a modified copy of a frozen dataclass; the copy goes through `__post_init__` again; `dataclasses.replace()`; a date. |
| `examples/ex06_namedtuple_typeddict.py` | A `NamedTuple` unpacks and compares like a tuple; a `TypedDict` is a plain dict at runtime, and checks nothing. |
| `examples/ex07_pydantic_boundary.py` | A Pydantic model validates and converts input, forbids unknown keys, and reports every problem in one `ValidationError`. |
| `exercises/exercise_boundary_model/starter.py` | The code the exercise starts from. |
| `solutions/exercise_boundary_model/solution.py` | The correction shown in the episode. |

## Requirements

Python 3.14 and Pydantic 2, a third-party library: `python -m pip install "pydantic>=2.11"`.
`ex05_replace.py` and `ex06_namedtuple_typeddict.py` use only the standard library;
`copy.replace()` exists since Python 3.13. The error type names printed by
`ex07_pydantic_boundary.py` come from Pydantic, and can change between its versions.

## How to follow along

Run an example from the `examples` folder, for example `python ex05_replace.py`. A comment such
as `# -> 5` shows what the line prints.

## Pause and predict

The three questions of the episode. Predict each answer before you read it.

1. The `Order` class checks in `__post_init__` that the amount is above zero. What does this
   call do?

   ```python
   new = copy.replace(order, amount=Decimal("0"))
   ```

2. `Coordinate` is a `NamedTuple`. True or False?

   ```python
   class Coordinate(NamedTuple):
       lat: float
       lon: float

   Coordinate(1, 2) == (1, 2)
   ```

3. This configuration model keeps the default `extra` setting, and the data contains a typo.
   What happens?

   ```python
   class Config(BaseModel):
       retries: int = 3

   data = {"retires": 5}
   Config.model_validate(data)
   ```

Answers:

1. It raises. The copy goes through `__init__` and `__post_init__`, like any new order, and an
   amount of zero is refused. No invalid order is created, and the original is untouched.
2. True. A named tuple is a tuple, and compares like one. That suits coordinates, and it is a
   trap for domain objects, where the generated equality of a dataclass requires the same class.
3. The key is ignored silently, and `retries` keeps its default, 3. With
   `model_config = ConfigDict(extra="forbid")`, the same data raises a `ValidationError` that
   names the key `retires`.

## Exercise — A boundary model and a frozen record (easy)

Orders arrive in the ingestion pipeline as JSON from several shops. `OrderIn` must validate that
input at the boundary, and `OrderRecord` is the domain object the pipeline passes around. Today a
record can be changed anywhere, it cannot be hashed, its fields can be passed by position,
nothing checks its values, a typo in a key is ignored, and `to_record` only raises
`NotImplementedError`. Fix `exercises/exercise_boundary_model/starter.py` so that:

- `OrderRecord` is frozen, slotted, hashable and keyword-only, with the same five fields:
  `order_id`, `customer_id`, `amount` (a `Decimal`), `currency` and `items`.
- `OrderRecord` enforces its own rules, even when it is built without `OrderIn`: an amount above
  0, otherwise `ValueError`; the currency normalized to a three-letter upper-case code (`usd`
  becomes `USD`, `EURO` is refused with `ValueError`); the items stored as a tuple.
- `OrderIn` converts `"12.50"` to a `Decimal`, strips and upper-cases the currency, and keeps
  `EUR` as the default currency.
- `OrderIn` raises `ValidationError` for an empty `order_id` or `customer_id`, an amount that is
  0, negative or not a number, a currency that is not three letters, and any unknown key.
- `to_record()` returns the equal `OrderRecord`, and `OrderIn.model_validate_json` works on JSON
  text, as `model_validate` does on a dict.

Example: `OrderIn.model_validate(raw).to_record()`, with `raw = {"order_id": "o1",
"customer_id": "c7", "amount": "12.50", "currency": " eur ", "items": ["sku-1"]}`, gives
`OrderRecord(order_id='o1', customer_id='c7', amount=Decimal('12.50'), currency='EUR',
items=('sku-1',))`. The same input with the typo `amout` is rejected, and the error names that
key. JSON text without a currency or items, read with `model_validate_json`, gives a record with
the currency `EUR` and the items `()`.

Hint: write one function that normalizes the currency, and call it from both places, the
`__post_init__` of `OrderRecord` and a `field_validator` in `OrderIn`. In a frozen class,
`__post_init__` stores a converted value with `object.__setattr__`.

## Solution

The `solutions/` folder holds the correction shown in the episode. Try the exercise first: the
solution is there to compare your reasoning, not to replace it.
