"""A class with no state and one method is a function in disguise."""


class EmailNormalizer:                       # anti-pattern: nothing to remember
    def normalize(self, email: str) -> str:
        return email.strip().lower()


def normalize_email(email: str) -> str:      # the same behavior, without ceremony
    return email.strip().lower()


print(EmailNormalizer().normalize(" Ada@Example.com "))   # -> ada@example.com
print(normalize_email(" Ada@Example.com "))               # -> ada@example.com
print(sorted(["B@example.com", "a@example.com"], key=normalize_email))  # -> ['a@example.com', 'B@example.com']
