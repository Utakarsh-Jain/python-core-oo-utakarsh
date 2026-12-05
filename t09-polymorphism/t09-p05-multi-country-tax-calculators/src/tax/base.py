from abc import ABC, abstractmethod
from decimal import Decimal

from money import Money


class TaxPolicy(ABC):
    @property
    @abstractmethod
    def rate(self) -> Decimal:
        pass

    def calculate(self, amount: Money) -> Money:
        tax_amount = (amount.amount * self.rate).quantize(Decimal("0.01"))
        return Money(tax_amount, amount.currency)
