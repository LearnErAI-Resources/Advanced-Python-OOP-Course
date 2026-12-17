"""A generator function runs lazily: each next() resumes it up to the next yield."""

from collections.abc import Iterable, Iterator

log: list[str] = []


def read_numbers(text: str) -> Iterator[int]:
    log.append("start")
    for token in text.split():
        log.append(f"yield {token}")
        yield int(token)
    log.append("done")


numbers = read_numbers("1 2")         # nothing runs yet
print(log)                            # -> []
print(next(numbers), log)             # -> 1 ['start', 'yield 1']
print(list(numbers), log)             # -> [2] ['start', 'yield 1', 'yield 2', 'done']


def all_numbers(texts: Iterable[str]) -> Iterator[int]:
    for text in texts:
        yield from read_numbers(text)  # delegate to another generator


print(list(all_numbers(["3 4", "5"])))            # -> [3, 4, 5]
squares = (n * n for n in all_numbers(["1 2 3"]))  # a generator expression
print(sum(squares))                               # -> 14
