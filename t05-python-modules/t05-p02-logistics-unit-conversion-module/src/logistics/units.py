"""
Problem: T05-P02 - Logistics Unit Conversion Module
Author: Utakarsh Jain

Convert distances and weights using reusable functions.
"""

import sys

MILES_PER_KILOMETER = 0.621371
POUNDS_PER_KILOGRAM = 2.20462


def km_to_miles(kilometers: float) -> float:
    """Convert kilometers to miles."""
    return kilometers * MILES_PER_KILOMETER


def kg_to_lb(kilograms: float) -> float:
    """Convert kilograms to pounds."""
    return kilograms * POUNDS_PER_KILOGRAM


def main() -> None:
    """Run the unit converter from the command line."""
    if len(sys.argv) != 3:
        print("Usage: python -m logistics.units <value> <km|kg>")
        return

    try:
        value = float(sys.argv[1])
    except ValueError:
        print("Error: value must be a number.")
        return

    unit = sys.argv[2].lower()

    if unit == "km":
        print(f"{km_to_miles(value):.2f} miles")
    elif unit == "kg":
        print(f"{kg_to_lb(value):.2f} lb")
    else:
        print("Error: unit must be km or kg.")


if __name__ == "__main__":
    main()
