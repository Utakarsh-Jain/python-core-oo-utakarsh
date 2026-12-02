"""
Problem: T03-P02 - Department-wise Salary Revision
Author: Utakarsh Jain

Revise salaries of Engineering department employees by 10%.
"""

import json
from typing import TypedDict


class Employee(TypedDict):
    """Store employee department and salary details."""

    dept: str
    salary: int


def revise_salaries(employees: dict[str, Employee]) -> dict[str, int]:
    """Return revised salaries for Engineering employees only."""
    return {
        name: round(details["salary"] * 1.10)
        for name, details in employees.items()
        if details["dept"] == "Eng"
    }


def main() -> None:
    """Accept employee data and display revised salaries."""
    employees: dict[str, Employee] = json.loads(
        input("Enter employee details as JSON: ")
    )

    # Calculate and display revised salaries.
    revised_salaries = revise_salaries(employees)
    print("Revised salaries:", revised_salaries)


if __name__ == "__main__":
    main()
