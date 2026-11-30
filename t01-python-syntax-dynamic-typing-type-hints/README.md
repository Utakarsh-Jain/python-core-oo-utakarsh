# Topic 1 - Python Syntax, Dynamic Typing and Type Hints

## Overview

This topic focuses on Python fundamentals, dynamic typing, type hints, type-safe calculations, and runtime validation using Python's typing module.

The problems are implemented using Python 3.11 and managed with `uv`.

## Learning Objectives

- Understand Python functions, variables, and data types.
- Work with type hints and return type annotations.
- Perform accurate financial calculations using `Decimal`.
- Normalize data from different input formats.
- Use `Literal` and `TypedDict` for structured type definitions.
- Perform runtime validation using Python type hints.
- Follow Python coding standards using Ruff, Black, and Mypy.

## Project Structure

```text
t01-python-syntax-dynamic-typing-type-hints/
Γöé
Γö£ΓöÇΓöÇ README.md
Γö£ΓöÇΓöÇ .venv/
Γö£ΓöÇΓöÇ uv.lock
Γöé
Γö£ΓöÇΓöÇ t01-p01-electricity-bill-by-tariff-slabs/
Γöé   Γö£ΓöÇΓöÇ README.md
Γöé   Γö£ΓöÇΓöÇ pyproject.toml
Γöé   Γö£ΓöÇΓöÇ requirements-dev.txt
Γöé   ΓööΓöÇΓöÇ src/
Γöé       ΓööΓöÇΓöÇ electricity_bill/
Γöé           Γö£ΓöÇΓöÇ __init__.py
Γöé           ΓööΓöÇΓöÇ billing.py
Γöé
Γö£ΓöÇΓöÇ t01-p02-employee-payslip-generator/
Γöé   Γö£ΓöÇΓöÇ README.md
Γöé   Γö£ΓöÇΓöÇ pyproject.toml
Γöé   Γö£ΓöÇΓöÇ requirements-dev.txt
Γöé   ΓööΓöÇΓöÇ src/
Γöé       ΓööΓöÇΓöÇ employee_payslip/
Γöé           Γö£ΓöÇΓöÇ __init__.py
Γöé           ΓööΓöÇΓöÇ payslip.py
Γöé
Γö£ΓöÇΓöÇ t01-p03-normalizing-vendor-price-feeds/
Γöé   Γö£ΓöÇΓöÇ README.md
Γöé   Γö£ΓöÇΓöÇ pyproject.toml
Γöé   Γö£ΓöÇΓöÇ requirements-dev.txt
Γöé   ΓööΓöÇΓöÇ src/
Γöé       ΓööΓöÇΓöÇ vendor_price/
Γöé           Γö£ΓöÇΓöÇ __init__.py
Γöé           ΓööΓöÇΓöÇ normalize.py
Γöé
Γö£ΓöÇΓöÇ t01-p04-type-safe-courier-rate-calculator/
Γöé   Γö£ΓöÇΓöÇ README.md
Γöé   Γö£ΓöÇΓöÇ pyproject.toml
Γöé   Γö£ΓöÇΓöÇ requirements-dev.txt
Γöé   ΓööΓöÇΓöÇ src/
Γöé       ΓööΓöÇΓöÇ courier_rate/
Γöé           Γö£ΓöÇΓöÇ __init__.py
Γöé           ΓööΓöÇΓöÇ calculator.py
Γöé
ΓööΓöÇΓöÇ t01-p05-webhook-payload-validator-using-type-hints/
    Γö£ΓöÇΓöÇ README.md
    Γö£ΓöÇΓöÇ pyproject.toml
    Γö£ΓöÇΓöÇ requirements-dev.txt
    ΓööΓöÇΓöÇ src/
        ΓööΓöÇΓöÇ payment_validator/
            Γö£ΓöÇΓöÇ __init__.py
            ΓööΓöÇΓöÇ validator.py
```

## Problems

### P01 - Electricity Bill by Tariff Slabs

**Objective:** Calculate electricity charges based on the number of units consumed and the applicable tariff slabs.

**Concepts Covered:**
- Functions and parameters
- Conditional statements
- Type hints
- Decimal arithmetic
- Financial calculations

### P02 - Employee Payslip Generator

**Objective:** Generate an employee payslip by calculating gross salary, provident fund deductions, and net salary.

**Concepts Covered:**
- User input
- Numeric data types
- Decimal arithmetic
- Function definitions
- Type annotations

### P03 - Normalizing Vendor Price Feeds

**Objective:** Normalize vendor prices received in different formats into a consistent Decimal representation with two decimal places.

**Concepts Covered:**
- Union types
- Type hints
- None handling
- String manipulation
- Exception handling
- Decimal quantization

### P04 - Type-Safe Courier Rate Calculator

**Objective:** Calculate courier delivery charges based on service type, package weight, delivery zone, and insurance selection.

**Concepts Covered:**
- Literal types
- Type-safe function parameters
- Decimal arithmetic
- Input validation
- Static type checking with Mypy

### P05 - Webhook Payload Validator Using Type Hints

**Objective:** Validate payment webhook payloads against a TypedDict schema and report all detected validation errors.

**Concepts Covered:**
- TypedDict
- Literal types
- NotRequired
- get_type_hints()
- get_origin()
- get_args()
- Runtime type validation
- JSON handling

## Environment Setup

Python version: 3.11+

This topic uses one shared virtual environment for all five problems.

Run the following commands from the Topic 1 directory:

```powershell
uv sync
```

Install development dependencies if required:

```powershell
uv pip install -r t01-p01-electricity-bill-by-tariff-slabs/requirements-dev.txt
```

## Running the Programs

Run each problem from the Topic 1 directory.

### P01

```powershell
uv run --active python t01-p01-electricity-bill-by-tariff-slabs/src/electricity_bill/billing.py
```

### P02

```powershell
uv run --active python t01-p02-employee-payslip-generator/src/employee_payslip/payslip.py
```

### P03

```powershell
uv run --active python t01-p03-normalizing-vendor-price-feeds/src/vendor_price/normalize.py
```

### P04

```powershell
uv run --active python t01-p04-type-safe-courier-rate-calculator/src/courier_rate/calculator.py
```

### P05

```powershell
uv run --active python t01-p05-webhook-payload-validator-using-type-hints/src/payment_validator/validator.py
```

## Code Quality Checks

Run Ruff to check code quality:

```powershell
uv run --active ruff check .
```

Check formatting:

```powershell
uv run --active ruff format --check .
```

Apply formatting when required:

```powershell
uv run --active ruff format .
```

Check type annotations:

```powershell
uv run --active ruff check . --select ANN
```

Run Mypy strict type checking on individual problems:

```powershell
uv run --active mypy --strict t01-p04-type-safe-courier-rate-calculator/src/courier_rate/calculator.py

uv run --active mypy --strict t01-p05-webhook-payload-validator-using-type-hints/src/payment_validator/validator.py
```

## Development Tools

| Tool | Purpose |
|---|---|
| Python 3.11 | Programming language |
| uv | Environment and dependency management |
| Ruff | Linting and formatting |
| Black | Code formatting |
| Mypy | Static type checking |

## Coding Standards

- Follow PEP 8 coding conventions.
- Use meaningful variable and function names.
- Add type hints to function parameters and return values.
- Use docstrings to describe public functions and modules.
- Use Decimal for financial calculations.
- Handle invalid inputs appropriately.
- Keep implementations simple and readable.

## Completion Status

| Problem | Title | Status |
|---|---|---|
| P01 | Electricity Bill by Tariff Slabs | Completed |
| P02 | Employee Payslip Generator | Completed |
| P03 | Normalizing Vendor Price Feeds | Completed |
| P04 | Type-Safe Courier Rate Calculator | Completed |
| P05 | Webhook Payload Validator Using Type Hints | Completed |

## Conclusion

Topic 1 covers the fundamentals of Python syntax, dynamic typing, type hints, and runtime validation. The five problems provide practical experience in writing structured, readable, and type-safe Python programs.
