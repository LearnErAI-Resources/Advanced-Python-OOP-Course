"""Four sources merged key by key; a source overrides only what it supplies."""

from typing import Any

Layer = dict[str, dict[str, Any]]

defaults: Layer = {"export": {"min_amount": 0.0, "dry_run": False, "output": "orders.jsonl"}}
from_file: Layer = {"export": {"min_amount": 10.0, "output": "daily.jsonl"}}
from_env: Layer = {"export": {"min_amount": 5.0}}
from_cli: Layer = {"export": {"dry_run": True}}   # only the options actually given


def merge(*layers: Layer) -> Layer:
    merged: Layer = {}
    for layer in layers:                          # lowest priority first
        for section, values in layer.items():
            merged.setdefault(section, {}).update(values)    # key by key
    return merged


config = merge(defaults, from_file, from_env, from_cli)
print(config["export"])    # -> {'min_amount': 5.0, 'dry_run': True, 'output': 'daily.jsonl'}
no_cli_options = merge(defaults, from_file, from_env, {})
print(no_cli_options["export"]["dry_run"])                # -> False

whole_sections = {**defaults, **from_file, **from_env}    # anti-pattern: replaces sections
print(whole_sections["export"])                           # -> {'min_amount': 5.0}
