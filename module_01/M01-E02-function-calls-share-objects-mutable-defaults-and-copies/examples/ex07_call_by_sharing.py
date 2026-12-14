"""A parameter is a new name for the caller's object."""


def add_audit_tag(tags: list[str]) -> None:
    tags.append("audited")         # mutation: the caller sees it


def reset_tags(tags: list[str]) -> None:
    tags = []                      # rebinding: only the local name moves
    tags.append("reset")


record_tags = ["vip"]
add_audit_tag(record_tags)
print(record_tags)                 # -> ['vip', 'audited']

reset_tags(record_tags)
print(record_tags)                 # -> ['vip', 'audited']
