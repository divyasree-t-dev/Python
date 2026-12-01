
from dataclasses import dataclass
from typing import NamedTuple

class Customer:
    def __init__(self, name, email, phone):
        self.name = name.strip()
        self.email = self.normalise_email(email)
        self.phone = phone.strip()

    @staticmethod
    def normalise_email(email):
        return email.strip().casefold()

    def __eq__(self, other):
        if not isinstance(other, Customer):
            return NotImplemented
        return self.email == other.email

    def __hash__(self):
        return hash(self.email)

    def __repr__(self):
        return (
            f"Customer(name={self.name!r}, "
            f"email={self.email!r}, phone={self.phone!r})"
        )

    def __str__(self):
        return f"{self.name} ({self.email})"

    @classmethod
    def from_csv_line(cls, line):
        name, email, phone = line.strip().split(",")
        return cls(name, email, phone)

    @staticmethod
    def is_valid_email(email):
        email = email.strip()
        return (
            "@" in email
            and "." in email.split("@")[-1]
            and " " not in email
        )

    @staticmethod
    def clean_name(full_name):
        cleaned = " ".join(full_name.strip().split())
        return cleaned.title()

    @staticmethod
    def split_name(full_name):
        parts = Customer.clean_name(full_name).split()
        if not parts:
            return "", ""
        return parts[0], " ".join(parts[1:])

    @staticmethod
    def mask_phone(phone):
        digits = "".join(char for char in phone if char.isdigit())
        if len(digits) <= 4:
            return "*" * len(digits)
        return "*" * (len(digits) - 4) + digits[-4:]

@dataclass(frozen=True)
class FrozenCustomer:
    name: str
    email: str
    phone: str

    def __post_init__(self):
        object.__setattr__(
            self, "email", self.email.strip().casefold()
        )

class CustomerTuple(NamedTuple):
    name: str
    email: str
    phone: str