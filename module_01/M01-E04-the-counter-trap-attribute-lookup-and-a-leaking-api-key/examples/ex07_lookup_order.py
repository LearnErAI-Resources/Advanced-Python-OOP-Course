"""Attribute lookup: the instance, then its class, then the base classes."""


class Step:
    timeout_s = 30
    kind = "generic"


class LoadStep(Step):
    kind = "load"


step = LoadStep()
step.timeout_s = 5

print(step.timeout_s)                    # -> 5
print(step.kind)                         # -> load
print(LoadStep.timeout_s)                # -> 30
print([cls.__name__ for cls in LoadStep.__mro__])  # -> ['LoadStep', 'Step', 'object']

print(getattr(step, "owner", "unknown"))  # -> unknown
try:
    print(step.owner)
except AttributeError as error:
    print(error)                         # -> 'LoadStep' object has no attribute 'owner'
