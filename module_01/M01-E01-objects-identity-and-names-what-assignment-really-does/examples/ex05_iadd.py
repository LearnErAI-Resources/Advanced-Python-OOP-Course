"""`+=` mutates a list but rebinds a tuple."""

steps = ["load"]
history = steps
steps += ["clean"]               # list.__iadd__ extends in place
print(history)                   # -> ['load', 'clean']

frozen_steps = ("load",)
frozen_history = frozen_steps
frozen_steps += ("clean",)       # tuples are immutable: a new tuple is built
print(frozen_history)            # -> ('load',)
print(frozen_steps)              # -> ('load', 'clean')
