"""The hand-written RecordKey as a frozen dataclass."""

from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class RecordKey:
    """Business identity of a customer record: normalized email + country."""

    email: str
    country: str

    def __post_init__(self) -> None:
        object.__setattr__(self, "email", self.email.strip().lower())
        object.__setattr__(self, "country", self.country.strip().upper())
