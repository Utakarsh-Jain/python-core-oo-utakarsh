
# P02 - Employee Payslip Generator

## Problem Statement

Generate an employee payslip using basic salary, HRA percentage and PF percentage.

## Requirements

- Read employee name.
- Read basic salary.
- Read HRA and PF percentages.
- Calculate gross salary.
- Calculate PF deduction on basic salary only.
- Calculate net pay.
- Display formatted payslip.

## Formulas

- HRA = Basic Salary * HRA Percentage / 100
- Gross Salary = Basic Salary + HRA
- PF = Basic Salary * PF Percentage / 100
- Net Pay = Gross Salary - PF

## Run

From the Topic 1 directory:

```powershell
uv run --active python t01-p02-employee-payslip-generator/src/employee_payslip/payslip.py
```

## Sample Input

```text
Employee name: Asha
Basic salary: 50000
HRA percentage: 40
PF percentage: 12
```

## Sample Output

```text
Employee : Asha
Gross    : 70000.00
PF       : 6000.00
Net pay  : 64000.00
```

## Development Checks

```powershell
uv run --active ruff check t01-p02-employee-payslip-generator/src
uv run --active ruff format --check t01-p02-employee-payslip-generator/src
uv run --active ruff check t01-p02-employee-payslip-generator/src --select ANN
```
