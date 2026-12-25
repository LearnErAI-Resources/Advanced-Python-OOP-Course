"""A syntax error is reported alone; semantic problems are reported together."""

from ingest_config import ConfigError, load_app_config

try:
    load_app_config("[export]\nmin_amount = ten\n", {})
except ConfigError as error:
    print(error.problems)      # -> ('config file line 2, column 14: Invalid value',)
    print(type(error.__cause__).__name__)      # -> TOMLDecodeError

PARSED = '[source]\npath = "orders.json"\n[export]\nretires = 5\n'
ENVIRON = {"INGEST_MIN_AMOUNT": "ten", "INGEST_MIN_AMOUNT_EUR": "5", "PATH": "/usr/bin"}
try:
    load_app_config(PARSED, ENVIRON)
except ConfigError as error:
    problems = error.problems
print(len(problems))                           # -> 4
print(problems[0])                             # -> config file export.retires: unknown key
print(problems[1])         # -> environment INGEST_MIN_AMOUNT: could not convert string to float: 'ten'
print(problems[2])                             # -> environment INGEST_MIN_AMOUNT_EUR: unknown variable
print(problems[3])                             # -> INGEST_WAREHOUSE_KEY is not set
