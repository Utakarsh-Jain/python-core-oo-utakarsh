"""
Problem: T04-P02 - Patient BMI Screening
Author: Utakarsh Jain

Calculate BMI and return its health category.
"""


def bmi_and_category(weight_kg: float, height_m: float) -> tuple[float, str]:
    """Calculate BMI and classify it into a category."""
    if weight_kg <= 0 or height_m <= 0:
        raise ValueError("Weight and height must be positive.")

    bmi = weight_kg / (height_m**2)

    # Determine the category using the calculated BMI.
    if bmi < 18.5:
        category = "Underweight"
    elif bmi < 25:
        category = "Normal"
    elif bmi < 30:
        category = "Overweight"
    else:
        category = "Obese"

    return round(bmi, 2), category


def main() -> None:
    """Accept patient measurements and display BMI results."""
    weight = float(input("Enter weight in kg: "))
    height = float(input("Enter height in metres: "))

    bmi, category = bmi_and_category(weight, height)

    print(f"BMI: {bmi:.2f}")
    print(f"Category: {category}")


if __name__ == "__main__":
    main()
