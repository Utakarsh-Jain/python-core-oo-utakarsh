# Topic 1 - Python Syntax, Dynamic Typing and Type Hints

## Overview

This topic focuses on Python fundamentals, dynamic typing, type hints, type-safe calculations, and runtime validation using Python's `typing` module.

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
│
├── README.md
├── .venv/
├── uv.lock
│
├── t01-p01-electricity-bill-by-tariff-slabs/
│   ├── README.md
│   ├── pyproject.toml
│   ├── requirements-dev.txt
│   └── src/
│       └── electricity_bill/
│           ├── __init__.py
│           └── billing.py
│
├── t01-p02-employee-payslip-generator/
│   ├── README.md
│   ├── pyproject.toml
│   ├── requirements-dev.txt
│   └── src/
│       └── employee_payslip/
│           ├── __init__.py
│           └── payslip.py
│
├── t01-p03-normalizing-vendor-price-feeds/
│   ├── README.md
│   ├── pyproject.toml
│   ├── requirements-dev.txt
│   └── src/
│       └── vendor_price/
│           ├── __init__.py
│           └── normalize.py
│
├── t01-p04-type-safe-courier-rate-calculator/
│   ├── README.md
│   ├── pyproject.toml
│   ├── requirements-dev.txt
│   └── src/
│       └── courier_rate/
│           ├── __init__.py
│           └── calculator.py
│
└── t01-p05-webhook-payload-validator-using-type-hints/
    ├── README.md
    ├── pyproject.toml
    ├── requirements-dev.txt
    └── src/
        └── payment_validator/
            ├── __init__.py
            └── validator.py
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

**Python Version:** 3.11+

This topic uses one shared virtual environment for all five problems.

Run the following commands from the Topic 1 directory.

### 1. Synchronize Dependencies

```powershell
uv sync
```

### 2. Install Development Dependencies

Install the development dependencies if required:

```powershell
uv pip install -r t01-p01-electricity-bill-by-tariff-slabs/requirements-dev.txt
```

## Running the Programs

Run each problem from the Topic 1 root directory.

### P01 - Electricity Bill

```powershell
uv run --active python t01-p01-electricity-bill-by-tariff-slabs/src/electricity_bill/billing.py
```

### P02 - Employee Payslip

```powershell
uv run --active python t01-p02-employee-payslip-generator/src/employee_payslip/payslip.py
```

### P03 - Vendor Price Normalization

```powershell
uv run --active python t01-p03-normalizing-vendor-price-feeds/src/vendor_price/normalize.py
```

### P04 - Courier Rate Calculator

```powershell
uv run --active python t01-p04-type-safe-courier-rate-calculator/src/courier_rate/calculator.py
```

### P05 - Webhook Payload Validator

```powershell
uv run --active python t01-p05-webhook-payload-validator-using-type-hints/src/payment_validator/validator.py
```

## Code Quality Checks

### 1. Ruff - Linting

Check code quality and identify potential issues:

```powershell
uv run --active ruff check .
```

### 2. Ruff - Formatting

Check whether the code follows formatting standards:

```powershell
uv run --active ruff format --check .
```

Apply formatting when required:

```powershell
uv run --active ruff format .
```

### 3. Type Annotation Checks

Check type annotation-related linting rules:

```powershell
uv run --active ruff check . --select ANN
```

### 4. Mypy - Strict Type Checking

Run strict type checking on individual problems:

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

Topic 1 covers the fundamentals of Python syntax, dynamic typing, type hints, and runtime validation.

The five problems provide practical experience in writing structured, readable, maintainable, and type-safe Python programs.


# Topic 2 - Python Collections

**Author:** Utakarsh Jain  
**Python Version:** 3.11+

## Overview

This topic covers Python's built-in collection data structures and their practical applications through industry-oriented problems.

The exercises focus on lists, tuples, dictionaries, sets, and deques, along with collection operations, data processing, and algorithmic thinking.

## Problems

| No. | Problem | Difficulty | Main Concepts |
|---|---|---|---|
| P01 | Hospital OPD Queue Manager | Intermediate | Lists, append, insert, pop, remove |
| P02 | Delivery Route Waypoints | Beginner | Tuples, unpacking, min, max |
| P03 | Multi-Warehouse Stock Consolidation | Intermediate | Dictionaries, dict.get(), merging |
| P04 | Social Network Follow Suggestions | Intermediate | Sets, dictionaries, sorting |
| P05 | Card Fraud Velocity Detector | Hard | Deque, sliding windows, sets |

---

## P01 - Hospital OPD Queue Manager

**Industry Scenario:** A hospital manages its outpatient department queue, giving emergency patients priority over regular patients.

**Problem:** Process queue operations such as registering patients, adding emergency patients, cancelling registrations, and serving the next patient.

**Concepts Learned:**
- Python lists
- `append()`, `insert()`, `pop()`, and `remove()`
- Queue management
- Conditional operations

**Execution:**

```powershell
uv run --active python t02-p01-hospital-opd-queue-manager/src/hospital_queue/queue_manager.py
```

## P02 - Delivery Route Waypoints

**Industry Scenario:** A delivery application processes geographical coordinates to understand the start, end, and boundaries of a delivery route.

**Problem:** Process a list of coordinate tuples, identify the starting and ending waypoints, and calculate the geographical bounding box.

**Concepts Learned:**
- Tuples and immutability
- Tuple unpacking
- List comprehensions
- `min()` and `max()`

**Execution:**

```powershell
uv run --active python t02-p02-delivery-route-waypoints/src/delivery_waypoints/waypoints.py
```

## P03 - Multi-Warehouse Stock Consolidation

**Industry Scenario:** A retailer consolidates stock quantities from multiple warehouses to identify products requiring replenishment.

**Problem:** Merge two warehouse inventory dictionaries by adding quantities for matching SKUs and identify low-stock products based on a reorder level.

**Concepts Learned:**
- Dictionary operations
- Dictionary merging
- `dict.get()`
- Sorting dictionary keys
- Inventory consolidation

**Execution:**

```powershell
uv run --active python t02-p03-multi-warehouse-stock-consolidation/src/stock_consolidation/inventory.py
```

## P04 - Social Network Follow Suggestions

**Industry Scenario:** A social networking application recommends accounts based on the follow relationships of people a user already follows.

**Problem:** Use a dictionary of sets to suggest accounts, rank them by the number of followees following them, and exclude the current user and already-followed accounts.

**Concepts Learned:**
- Dictionaries containing sets
- Set membership
- Nested iteration
- Dictionary counting using `get()`
- Custom sorting

**Execution:**

```powershell
uv run --active python t02-p04-social-network-follow-suggestions/src/follow_suggestions/suggestions.py
```

## P05 - Card Fraud Velocity Detector

**Industry Scenario:** A payment company detects suspicious card activity using transaction frequency and device usage patterns.

**Problem:** Process transactions in timestamp order and generate alerts when:
- A card makes more than 3 transactions within 60 seconds.
- A card uses 3 or more distinct devices within 10 minutes.

Only the first transaction triggering each rule per card is reported.

**Concepts Learned:**
- `collections.deque`
- Dictionary of deques
- Sliding-window algorithms
- Set operations
- Timestamp-based processing

**Execution:**

```powershell
uv run --active python t02-p05-card-fraud-velocity-detector/src/fraud_detector/detector.py
```

---

## Development Setup

The topic uses one shared virtual environment for all five problems.

**Create environment:**

```powershell
uv venv --python 3.11
```

**Activate environment:**

```powershell
.\.venv\Scripts\Activate.ps1
```

**Install development tools:**

```powershell
uv pip install ruff mypy
```

## Code Quality Checks

Run the following commands from the Topic 2 root directory:

```powershell
uv run --active ruff format .
uv run --active ruff check .
uv run --active ruff format --check .
uv run --active mypy --strict .
```

## Technologies Used

- Python 3.11+
- uv – Python package and environment management
- Ruff – Formatting and linting
- Mypy – Static type checking
- Git and GitHub – Version control

## Learning Outcomes

After completing this topic, the following concepts have been practised:

1. Managing queues using Python lists.
2. Understanding tuple immutability and unpacking.
3. Merging dictionaries and consolidating inventory.
4. Applying set operations to recommendation systems.
5. Implementing sliding-window algorithms using deques.
6. Using Python collections to solve practical industry problems.

---

**Author:** Utakarsh Jain  
**Repository:** Python Core & OO Python
