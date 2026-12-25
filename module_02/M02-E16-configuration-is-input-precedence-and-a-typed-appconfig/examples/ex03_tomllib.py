"""tomllib: typed values from a TOML document, and a syntax error with its position."""

import tomllib

DOCUMENT = """
[source]
path = "orders.json"

[export]
min_amount = 10.0
dry_run = false
"""

data = tomllib.loads(DOCUMENT)                 # tomllib.load(file) needs mode "rb"
print(data["export"])                          # -> {'min_amount': 10.0, 'dry_run': False}
print(type(data["export"]["dry_run"]).__name__)    # -> bool

try:
    tomllib.loads("[export]\nmin_amount = ten\n")
except tomllib.TOMLDecodeError as error:
    print(error.lineno, error.colno, error.msg)    # -> 2 14 Invalid value
