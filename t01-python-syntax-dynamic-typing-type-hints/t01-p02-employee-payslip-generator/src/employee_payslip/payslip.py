"""Generate employee payslips."""

from decimal import Decimal, InvalidOperation


def calculate_payslip(
    basic_salary: Decimal,
    hra_percentage: Decimal,
    pf_percentage: Decimal,
) -> tuple[Decimal, Decimal, Decimal]:
    """Calculate gross salary, PF deduction and net pay."""
    if basic_salary < 0 or hra_percentage < 0 or pf_percentage < 0:
        raise ValueError("Salary and percentages cannot be negative.")

    hra = basic_salary * hra_percentage / Decimal(100)
    gross_salary = basic_salary + hra
    pf = basic_salary * pf_percentage / Decimal(100)
    net_pay = gross_salary - pf

    return gross_salary, pf, net_pay


if __name__ == "__main__":
    try:
        name = input("Employee name: ")
        basic_salary = Decimal(input("Basic salary: "))
        hra_percentage = Decimal(input("HRA percentage: "))
        pf_percentage = Decimal(input("PF percentage: "))

        gross, pf, net = calculate_payslip(
            basic_salary,
            hra_percentage,
            pf_percentage,
        )

        print(f"\nEmployee : {name}")
        print(f"Gross    : {gross:.2f}")
        print(f"PF       : {pf:.2f}")
        print(f"Net pay  : {net:.2f}")

    except (ValueError, InvalidOperation) as error:
        print(f"Error: {error}")
