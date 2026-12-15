"""Caching instances in __new__: same key, same object. But __init__ reruns."""

from typing import ClassVar


class Currency:
    _cache: ClassVar[dict[str, Currency]] = {}  # shared on purpose: it is the cache

    def __new__(cls, code: str) -> Currency:
        key = code.upper()
        if key not in cls._cache:
            cls._cache[key] = object.__new__(cls)
        return cls._cache[key]

    def __init__(self, code: str) -> None:       # anti-pattern with a cache
        self.code = code.upper()
        self.conversions = 0                     # reset at every Currency(...) call


eur = Currency("eur")
eur.conversions += 1
print(Currency("EUR") is eur)                    # -> True
print(eur.conversions)                           # -> 0


class CachedCurrency:
    _cache: ClassVar[dict[str, CachedCurrency]] = {}
    code: str                                    # declared: set in __new__
    conversions: int

    def __new__(cls, code: str) -> CachedCurrency:
        key = code.upper()
        if key not in cls._cache:                # initialize once, on creation
            instance = object.__new__(cls)
            instance.code = key
            instance.conversions = 0
            cls._cache[key] = instance
        return cls._cache[key]


usd = CachedCurrency("usd")
usd.conversions += 1
print(CachedCurrency("USD").conversions)         # -> 1
