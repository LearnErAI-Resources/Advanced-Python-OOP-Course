"""itertools: slicing, chaining, grouping and batching iterators lazily."""

from itertools import batched, chain, groupby, islice
from operator import itemgetter

print(list(islice(range(100), 2, 9, 3)))      # -> [2, 5, 8]
print(list(chain(["a", "b"], ("c",))))        # -> ['a', 'b', 'c']

events = [("fr", "o1"), ("fr", "o2"), ("de", "o3"), ("fr", "o4")]
runs = [(key, [e[1] for e in group]) for key, group in groupby(events, key=itemgetter(0))]
print(runs)               # -> [('fr', ['o1', 'o2']), ('de', ['o3']), ('fr', ['o4'])]

by_country = sorted(events, key=itemgetter(0))          # sort by the same key first
groups = {key: [e[1] for e in group] for key, group in groupby(by_country, key=itemgetter(0))}
print(groups)                         # -> {'de': ['o3'], 'fr': ['o1', 'o2', 'o4']}

print(list(batched(range(5), 2, strict=False)))  # -> [(0, 1), (2, 3), (4,)]
try:
    print(list(batched(range(5), 2, strict=True)))
except ValueError as error:
    print(error)                      # -> batched(): incomplete batch
