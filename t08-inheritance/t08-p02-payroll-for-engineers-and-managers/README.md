# P02 - Payroll for Engineers and Managers

## Overview

A Python payroll system demonstrating inheritance and method overriding. The `Employee` base class stores common employee information, while `Engineer` and `Manager` extend the parent's payroll calculation with their respective benefits.

## Project Structure

```text
t08-p02-payroll-for-engineers-and-managers/
├── src/
│   └── payroll/
│       ├── __init__.py
│       └── employee.py
├── main.py
├── pyproject.toml
├── requirements.txt
└── README.md
```

## Classes and Functionality

### Employee

- Stores employee name and base salary.
- `monthly_pay()` returns the base salary.

### Engineer

- Inherits from `Employee`.
- Accepts a performance bonus percentage.
- Uses `super().__init__()` to initialize common employee data.
- Extends `monthly_pay()` to include the performance bonus.

### Manager

- Inherits from `Employee`.
- Accepts the number of direct reports.
- Uses `super().__init__()` to initialize common employee data.
- Extends `monthly_pay()` with an allowance of Rs. 2,000 per direct report.

## Payroll Calculations

| Employee | Calculation            | Monthly Pay |
| -------- | ---------------------- | ----------: |
| Engineer | 80,000 + 10% bonus     |    88,000.0 |
| Manager  | 1,00,000 + (5 × 2,000) |    1,10,000 |

## Setup and Execution

Run these commands from the `t08-inheritance` directory.

Install dependencies:

```powershell
uv pip install -r .\t08-p02-payroll-for-engineers-and-managers\requirements.txt
```

Navigate to the project:

```powershell
cd .\t08-p02-payroll-for-engineers-and-managers
```

Set the Python module path and run:

```powershell
$env:PYTHONPATH = "src"
python main.py
```

Enter the engineer's name, base salary, bonus percentage, manager's name, base salary, and team size when prompted.

## Quality Checks

Run from the `t08-inheritance` directory:

```powershell
uv run --active python -m black --check .\t08-p02-payroll-for-engineers-and-managers
uv run --active ruff check .\t08-p02-payroll-for-engineers-and-managers
uv run --active ruff format --check .\t08-p02-payroll-for-engineers-and-managers
uv run --active mypy --strict .\t08-p02-payroll-for-engineers-and-managers\src
```

## Concepts Learned

- Inheritance
- `super().__init__()` for parent initialization
- Method overriding
- Extending parent class behavior using `super()`
- Reusing common employee logic

## Industry Skill

Implementing different payroll rules for employee roles while reusing shared employee data and salary calculation logic.

**Author:** Utakarsh Jain
