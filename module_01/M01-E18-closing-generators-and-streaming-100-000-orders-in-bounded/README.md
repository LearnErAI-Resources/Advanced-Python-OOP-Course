# M01-E18 — Closing generators and streaming 100,000 orders in bounded memory

Companion files for the episode *Closing Generators and Streaming 100,000 Orders in Bounded
Memory*: the five example scripts shown on screen, the code exercise 1 starts from, and the
corrections of the two exercises.

## What is inside

| File | What it shows |
| --- | --- |
| `examples/ex07_closing_generators.py` | A generator's `finally` runs when it is exhausted or closed: `close()` raises `GeneratorExit` at the paused `yield`. |
| `examples/early_stop.py` | Stopping early is not closing: the code that created the generator calls `close()`, even after an error. |
| `examples/ex08_holding_reader.py` | A reader that holds an open stream: one pass, `close()`, and `weakref.finalize` on the stream's own `close`. |
| `examples/ex09_orders_naive.py` | Read everything, then batch: the memory peak grows with the file. |
| `examples/ex10_orders_stream.py` | A reusable source that streams batches: the peak is set by the batch size. |
| `exercises/exercise_1_chunked_reader/starter.py` | The code exercise 1 starts from. |
| `solutions/*/solution.py` | The corrections shown in the episode. |

## Requirements

Python 3.14. The scripts use only the standard library. `itertools.batched` exists since Python
3.12, and its `strict` parameter since Python 3.13.

## How to follow along

Run an example from the `examples` folder, for example `python ex07_closing_generators.py`. A
comment such as `# -> file closed` shows what the line prints. The two order examples write a
CSV file of 100,000 rows to a temporary folder, and delete it at the end.

## Pause and predict

The question of the episode. Predict the answer before you read it.

`numbered_lines` is the generator of `ex07_closing_generators.py`. The consumer reads one line,
and stops there. What closes the file?

```python
lines = numbered_lines(path)
print(next(lines))
# the consumer stops here
```

Answer: its `finally` or `with` block, run by `close()` or when the generator is collected. Here,
`lines` still refers to the generator, so the file stays open until `close()` is called, or until
`lines` goes away. To choose the moment, call `close()`.

## Exercise 1 — A chunked file reader (easy)

Log and export files can be several gigabytes, so a `ChunkedFileReader` hands out their lines in
chunks, and the pipeline never holds a whole file. Today it opens the file in `__init__`: a second
loop gets nothing, the file is never closed, the lines keep their newline and a short last chunk
is lost. Fix `exercises/exercise_1_chunked_reader/starter.py` so that:

- `ChunkedFileReader(path, *, chunk_size)` takes `chunk_size` by name only; below 1, it raises
  `ValueError`.
- Creating a reader opens nothing: it works before the file exists.
- Each pass yields lists of at most `chunk_size` lines, without the newline; the last list may be
  shorter, and an empty file yields nothing.
- The reader can be iterated again, and two passes can run at the same time, each from the first
  line.
- Each pass closes its file when it ends, or as soon as a consumer that stops early calls
  `close()` on its iterator.

Example: a file of five lines, `event 0` to `event 4`, read with `chunk_size=2`, gives
`[['event 0', 'event 1'], ['event 2', 'event 3'], ['event 4']]`.

Hint: move the `open` from `__init__` into a generator `__iter__`, inside a `with` block, and let
`itertools.batched` do the chunking.

## Exercise 2 — A sliding window over a stream (challenge)

A monitoring job reads a stream of latency measurements that never ends, and computes a rolling
average over the last three values: it needs every run of three consecutive values. Write
`sliding_window`, starting from this signature (`Iterable` and `Iterator` come from
`collections.abc`, `deque` from `collections`):

```python
def sliding_window[T](
    items: Iterable[T], size: int
) -> Iterator[tuple[T, ...]]:
    ...
```

`T` is a type parameter: the tuples hold the same type of items as the input.

- Yield every run of `size` consecutive items, as a tuple, in order.
- Keep the memory bounded: it must work on an endless iterator, so no list of the input.
- With fewer items than `size`, yield nothing; with `size` below 1, raise `ValueError`.

Examples: `sliding_window([1, 2, 3, 4], 2)` gives `(1, 2)`, `(2, 3)`, `(3, 4)`;
`sliding_window("ab", 3)` gives nothing; `islice(sliding_window(count(), 3), 2)` gives
`(0, 1, 2)`, `(1, 2, 3)`.

Hint: `collections.deque(maxlen=size)` drops its oldest item when a new one is appended. Yield a
`tuple` copy once the deque is full, and think about why a copy.

## Solutions

The `solutions/` folder holds the corrections shown in the episode, one folder per exercise. Try
each exercise first: the solutions are there to compare your reasoning, not to replace it.
