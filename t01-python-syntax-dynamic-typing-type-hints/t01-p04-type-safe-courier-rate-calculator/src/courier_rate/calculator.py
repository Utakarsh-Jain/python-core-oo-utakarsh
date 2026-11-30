"""Calculate courier delivery charges using type-safe inputs."""

from decimal import Decimal
from typing import Literal, cast


def ship_cost(
    service: Literal["standard", "express"],
    weight_kg: float,
    zone: Literal["local", "national"],
    insured: bool = False,
) -> Decimal:
    """Calculate courier cost based on service, weight and delivery zone."""

    # Validate the selected courier service.
    if service not in ("standard", "express"):
        raise ValueError("Invalid courier service.")

    # Validate the delivery zone.
    if zone not in ("local", "national"):
        raise ValueError("Invalid delivery zone.")

    # Package weight must always be positive.
    if weight_kg <= 0:
        raise ValueError("Weight must be positive.")

    # Calculate the base cost according to the selected service.
    # Decimal is used to avoid floating-point inaccuracies in money calculations.
    if service == "standard":
        cost = Decimal(40) + Decimal(str(weight_kg)) * Decimal(12)
    else:
        cost = Decimal(90) + Decimal(str(weight_kg)) * Decimal(20)

    # National deliveries cost 1.5 times the calculated base cost.
    if zone == "national":
        cost *= Decimal("1.5")

    # Add 2% to the cost when insurance is selected.
    if insured:
        cost *= Decimal("1.02")

    # Round the final courier charge to two decimal places.
    return cost.quantize(Decimal("0.01"))


if __name__ == "__main__":
    try:
        # Read courier details from the user.
        service_input = input("Service (standard/express): ").strip()
        weight = float(input("Weight in kg: "))
        zone_input = input("Zone (local/national): ").strip()
        insured_input = input("Insurance required? (yes/no): ").strip().lower()

        # Validate user input before passing it to the function.
        if service_input not in ("standard", "express"):
            raise ValueError("Invalid courier service.")

        if zone_input not in ("local", "national"):
            raise ValueError("Invalid delivery zone.")

        if insured_input not in ("yes", "no"):
            raise ValueError("Enter yes or no for insurance.")

        # Tell the type checker that these strings match the Literal types.
        service = cast(Literal["standard", "express"], service_input)
        zone = cast(Literal["local", "national"], zone_input)

        # Calculate the final courier charge.
        result = ship_cost(
            service,
            weight,
            zone,
            insured_input == "yes",
        )

        # Display the result with two decimal places.
        print(f"Courier cost: {result:.2f}")

    except ValueError as error:
        # Display validation errors instead of crashing the program.
        print(f"Error: {error}")
