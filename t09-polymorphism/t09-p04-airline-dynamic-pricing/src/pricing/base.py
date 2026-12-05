from abc import ABC, abstractmethod


class PricingStrategy(ABC):
    @abstractmethod
    def apply(self, current_price: float, context: dict[str, object]) -> float:
        pass
