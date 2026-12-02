"""
Problem: T04-P01 - Forex Currency Converter
Author: Utakarsh Jain

Convert currency amounts using exchange rates and an optional fee.
"""

from typing import TypeAlias

RateTable: TypeAlias = dict[tuple[str, str], float]

# Default exchange rate table.
DEFAULT_RATES: RateTable = {
    ("USD", "INR"): 83.0,
}


def convert(
    amount: float,
    from_cur: str = "USD",
    to_cur: str = "INR",
    rates: RateTable | None = None,
    *,
    fee_pct: float = 0.0,
) -> float:
    """Convert currency and deduct the optional fee percentage."""
    exchange_rates = DEFAULT_RATES if rates is None else rates

    # Use a rate of 1 when converting to the same currency.
    if from_cur == to_cur:
        rate = 1.0
    else:
        rate = exchange_rates.get((from_cur, to_cur), 0.0)

    if rate <= 0:
        raise ValueError("Exchange rate not available.")

    if amount < 0 or fee_pct < 0:
        raise ValueError("Amount and fee percentage cannot be negative.")

    converted_amount = amount * rate

    # Deduct the payment partner fee as shown in the workbook sample.
    final_amount = converted_amount * (1 - fee_pct / 100)

    return round(final_amount, 2)


def main() -> None:
    """Accept conversion details and display the converted amount."""
    amount = float(input("Enter amount: "))

    from_cur = input("Enter source currency (default USD): ").strip().upper()
    to_cur = input("Enter target currency (default INR): ").strip().upper()
    fee_input = input("Enter fee percentage (default 0): ").strip()

    # Apply default values when optional inputs are left blank.
    from_cur = from_cur or "USD"
    to_cur = to_cur or "INR"
    fee_pct = float(fee_input) if fee_input else 0.0

    result = convert(amount, from_cur, to_cur, fee_pct=fee_pct)

    print(f"Converted amount: {result:.2f}")


if __name__ == "__main__":
    main()
