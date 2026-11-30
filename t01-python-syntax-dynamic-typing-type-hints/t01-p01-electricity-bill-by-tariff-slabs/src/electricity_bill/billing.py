"""Calculate electricity bills using tariff slabs."""

from decimal import Decimal


def calculate_bill(
    units: int,
) -> tuple[Decimal, Decimal, Decimal]:
    """Calculate energy charge, fixed charge and total payable."""
    if units < 0:
        raise ValueError("Units consumed cannot be negative.")

    if units <= 100:
        energy_charge = Decimal("0.00")
    elif units <= 200:
        energy_charge = Decimal(units - 100) * Decimal("2.50")
    else:
        energy_charge = Decimal(100) * Decimal("2.50") + Decimal(units - 200) * Decimal(
            "4.00"
        )

    fixed_charge = Decimal("50.00")
    total_payable = energy_charge + fixed_charge

    return energy_charge, fixed_charge, total_payable


if __name__ == "__main__":
    try:
        units = int(input("Units consumed: "))

        energy, fixed, total = calculate_bill(units)

        print(f"Units: {units}")
        print(f"Energy charge: {energy:.2f}")
        print(f"Fixed charge: {fixed:.2f}")
        print(f"Total payable: {total:.2f}")

    except ValueError as error:
        print(f"Error: {error}")
