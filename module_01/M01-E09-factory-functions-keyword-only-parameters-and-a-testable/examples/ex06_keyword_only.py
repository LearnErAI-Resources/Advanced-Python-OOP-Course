"""`*` makes the following parameters keyword-only; `/` makes the previous positional-only."""


def export_unclear(path: str, compress: bool, overwrite: bool) -> str:
    return f"{path} compress={compress} overwrite={overwrite}"


# Which flag is which? The reader of the call cannot tell.
print(export_unclear("out.csv", True, False))   # -> out.csv compress=True overwrite=False


def export(path: str, /, *, compress: bool = False, overwrite: bool = False) -> str:
    return f"{path} compress={compress} overwrite={overwrite}"


print(export("out.csv", overwrite=True))        # -> out.csv compress=False overwrite=True

try:
    export("out.csv", True, False)
except TypeError as error:
    print(error)            # -> export() takes 1 positional argument but 3 were given
