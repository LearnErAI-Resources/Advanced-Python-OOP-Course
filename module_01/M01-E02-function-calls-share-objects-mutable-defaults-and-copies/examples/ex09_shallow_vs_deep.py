"""A shallow copy shares the nested objects; a deep copy does not."""

import copy

raw = {"id": 7, "tags": ["new"]}

shallow = copy.copy(raw)          # same as dict(raw) or raw.copy()
shallow["id"] = 8                 # top level: independent
shallow["tags"].append("vip")     # nested list: still shared
print(raw)                        # -> {'id': 7, 'tags': ['new', 'vip']}

deep = copy.deepcopy(raw)         # copies the nested list too
deep["tags"].append("churned")
print(raw["tags"])                # -> ['new', 'vip']
print(deep["tags"])               # -> ['new', 'vip', 'churned']

targeted = {**raw, "tags": [*raw["tags"]]}  # copy only what you will change
print(targeted["tags"] is raw["tags"])      # -> False
