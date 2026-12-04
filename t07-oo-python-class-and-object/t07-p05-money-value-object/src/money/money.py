# Immutable money value object with safe arithmetic operations

from dataclasses import dataclass
from decimal import Decimal


class CurrencyMismatchError(Exception):
    """Raised when money values use different currencies."""


@dataclass(frozen=True, eq=False)
class Money:
    amount: Decimal
    currency: str

    def __post_init__(self) -> None:
        if not isinstance(self.amount, Decimal):
            raise TypeError("Amount must be a Decimal")

        if not self.currency:
            raise ValueError("Currency cannot be empty")

    # Validate currency before arithmetic
    def _check_currency(self, other: "Money", operation: str) -> None:
        if self.currency != other.currency:
            raise CurrencyMismatchError(
                f"cannot {operation} {other.currency} to {self.currency}"
            )

    # Add two money values
    def __add__(self, other: object) -> "Money":
        if not isinstance(other, Money):
            return NotImplemented

        self._check_currency(other, "add")
        return Money(self.amount + other.amount, self.currency)

    # Subtract two money values
    def __sub__(self, other: object) -> "Money":
        if not isinstance(other, Money):
            return NotImplemented

        self._check_currency(other, "subtract")
        return Money(self.amount - other.amount, self.currency)

    # Multiply money by an integer
    def __mul__(self, multiplier: int) -> "Money":
        if not isinstance(multiplier, int) or isinstance(multiplier, bool):
            return NotImplemented

        return Money(self.amount * multiplier, self.currency)

    # Compare money values
    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Money):
            return NotImplemented

        return self.amount == other.amount and self.currency == other.currency

    # Compare money values for sorting
    def __lt__(self, other: object) -> bool:
        if not isinstance(other, Money):
            return NotImplemented

        self._check_currency(other, "compare")
        return self.amount < other.amount

    # Make money objects usable in sets and dictionary keys
    def __hash__(self) -> int:
        return hash((self.amount, self.currency))

    # Return a readable representation
    def __repr__(self) -> str:
        return f"Money({self.amount}, '{self.currency}')"
