from pricing.base import PricingStrategy


def price(
    base: float,
    context: dict[str, object],
    strategies: list[PricingStrategy],
) -> float:
    if base < 0:
        raise ValueError("Base price cannot be negative")

    current_price = base

    for strategy in strategies:
        current_price = strategy.apply(current_price, context)

    return round(current_price, 2)
