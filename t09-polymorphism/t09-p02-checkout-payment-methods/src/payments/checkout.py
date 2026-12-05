# Checkout using duck typing


def checkout(methods: list[object], amount: float) -> list[str]:
    if amount <= 0:
        raise ValueError("Payment amount must be positive")

    return [method.pay(amount) for method in methods]  # type: ignore[attr-defined]
