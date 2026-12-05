# Abstract policy defining the premium calculation workflow

from abc import ABC, abstractmethod


class Policy(ABC):
    def premium(self) -> float:
        base = self.base_premium()
        loading = self.risk_loading(base)
        discount = self.discounts(base)

        return base + loading - discount

    @abstractmethod
    def base_premium(self) -> float:
        pass

    @abstractmethod
    def risk_loading(self, base: float) -> float:
        pass

    @abstractmethod
    def discounts(self, base: float) -> float:
        pass
