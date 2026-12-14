"""Mutation is seen through every name; rebinding is not."""

record = {"id": 7, "tags": ["new"]}
alias = record                    # binds a second name, copies nothing

alias["tags"].append("vip")       # mutation of the shared object
print(record["tags"])             # -> ['new', 'vip']

alias = {"id": 8, "tags": []}     # rebinding: only `alias` moves
print(record["id"])               # -> 7

label = "raw"                     # str is immutable
saved = label
label = label.upper()             # creates a NEW string, rebinds `label`
print(saved, label)               # -> raw RAW
