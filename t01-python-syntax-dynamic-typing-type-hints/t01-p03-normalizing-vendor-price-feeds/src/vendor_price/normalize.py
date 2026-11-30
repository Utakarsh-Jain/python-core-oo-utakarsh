"""Normalize vendor prices into Decimal values."""

from decimal import Decimal


def normalize_price(
    value: int | float | str | None,  # noqa: PYI041
) -> Decimal | None:
    """Convert a vendor price into a Decimal with two decimal places."""
    if value is None:
        return None

    if type(value) not in (int, float, str):
        raise TypeError("Price must be an integer, float, string or None.")

    price = str(value).replace(",", "").strip()

    return Decimal(price).quantize(Decimal("0.01"))


if __name__ == "__main__":
    raw_price = input("Enter vendor price (or None): ")

    if raw_price.strip().lower() == "none":
        vendor_price = None
    else:
        vendor_price = raw_price

    try:
        print("Normalized price:", normalize_price(vendor_price))
    except (ValueError, ArithmeticError) as error:
        print("Error:", error)
