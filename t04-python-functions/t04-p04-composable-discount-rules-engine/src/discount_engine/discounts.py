"""
Problem: T04-P04 - Composable Discount Rules Engine
Author: Utakarsh Jain

Apply reusable discount rules using closures and functions.
"""

from collections.abc import Callable

DiscountRule = Callable[[float], float]


def percent_off(pct: float) -> DiscountRule:
    """Return a function that deducts a percentage from the price."""

    def apply(price: float) -> float:
        return price * (1 - pct / 100)

    return apply


def flat_off(amount: float) -> DiscountRule:
    """Return a function that deducts a fixed amount from the price."""

    def apply(price: float) -> float:
        return price - amount

    return apply


def min_price(floor: float) -> DiscountRule:
    """Return a function that maintains the minimum price."""

    def apply(price: float) -> float:
        return max(price, floor)

    return apply


def apply_discounts(price: float, rules: list[DiscountRule]) -> float:
    """Apply discount rules sequentially and return the final price."""
    for rule in rules:
        price = rule(price)

    return round(price, 2)


def main() -> None:
    """Accept discount rules and calculate the final price."""
    price = float(input("Enter original price: "))
    rules: list[DiscountRule] = []

    print("Available rules: percent, flat, minimum")
    selected_rules = input("Enter rules in order (comma-separated): ")

    for selected in selected_rules.split(","):
        rule = selected.strip().lower()

        if rule == "percent":
            pct = float(input("Enter discount percentage: "))
            rules.append(percent_off(pct))

        elif rule == "flat":
            amount = float(input("Enter flat discount amount: "))
            rules.append(flat_off(amount))

        elif rule == "minimum":
            floor = float(input("Enter minimum price: "))
            rules.append(min_price(floor))

        else:
            print(f"Unknown rule ignored: {rule}")

    final_price = apply_discounts(price, rules)
    print(f"Final price: {final_price:.2f}")


if __name__ == "__main__":
    main()
