from pricing.base import PricingStrategy


class LastMinute(PricingStrategy):
    def apply(self, current_price: float, context: dict[str, object]) -> float:
        days = context.get("days_to_departure", 0)

        if isinstance(days, (int, float)) and 0 <= days <= 7:
            return current_price * 1.40

        return current_price


class EarlyBird(PricingStrategy):
    def apply(self, current_price: float, context: dict[str, object]) -> float:
        days = context.get("days_to_departure", 0)

        if isinstance(days, (int, float)) and days > 60:
            return current_price * 0.85

        return current_price


class Loyalty(PricingStrategy):
    def apply(self, current_price: float, context: dict[str, object]) -> float:
        tier = context.get("tier")

        if isinstance(tier, str) and tier.lower() == "gold":
            return current_price * 0.95

        return current_price
