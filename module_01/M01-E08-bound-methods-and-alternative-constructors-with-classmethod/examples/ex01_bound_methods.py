"""`obj.method` is a bound method: the function plus the object it will receive."""


class Tokenizer:
    def __init__(self, lowercase: bool) -> None:
        self.lowercase = lowercase

    def tokenize(self, text: str) -> list[str]:
        words = text.split()
        return [word.lower() for word in words] if self.lowercase else words


tok = Tokenizer(lowercase=True)
bound = tok.tokenize                              # not called yet: a method object
print(bound.__self__ is tok)                      # -> True
print(bound.__func__ is vars(Tokenizer)["tokenize"])  # -> True

print(bound("Hello World"))                       # -> ['hello', 'world']
print(Tokenizer.tokenize(tok, "Hello World"))     # -> ['hello', 'world']
print(list(map(tok.tokenize, ["A B", "C D"])))    # -> [['a', 'b'], ['c', 'd']]

# Each attribute access builds a new bound method object:
print(tok.tokenize is tok.tokenize, tok.tokenize == tok.tokenize)  # -> False True
