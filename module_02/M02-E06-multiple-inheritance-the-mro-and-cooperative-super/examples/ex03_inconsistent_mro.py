"""When the C3 rules contradict each other, the class statement fails."""


class Step:
    pass


class Validate(Step):
    pass


class Deduplicate(Step):
    pass


try:
    class Broken(Step, Validate):      # base listed before its own subclass
        pass
except TypeError as error:
    print(str(error).split("for ")[-1])           # -> bases Step, Validate


class ValidateFirst(Validate, Deduplicate):
    pass


class DeduplicateFirst(Deduplicate, Validate):
    pass


try:
    class Both(ValidateFirst, DeduplicateFirst):   # parents disagree on the order
        pass
except TypeError as error:
    print(str(error).split("for ")[-1])           # -> bases Validate, Deduplicate
