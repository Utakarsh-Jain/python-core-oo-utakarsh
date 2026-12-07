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

---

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


---

# Topic 3 - Python Comprehensions

**Author:** Utakarsh Jain  
**Topic:** Comprehensions  
**Difficulty Levels:** Easy, Intermediate, Hard  
**Python Version:** 3.11+

## Overview

This topic focuses on Python comprehensions for filtering, transforming, and processing collections efficiently. It covers list, dictionary, and set comprehensions, nested comprehensions, generator expressions, and memory profiling.

## Learning Objectives

- Understand and implement list comprehensions.
- Use dictionary comprehensions for filtering and transforming data.
- Apply set comprehensions to extract unique values.
- Work with nested comprehensions and 2D lists.
- Use `zip()` for column-wise data processing.
- Understand generator expressions and lazy evaluation.
- Measure memory consumption using `tracemalloc`.

## Problems

### 3.1 – In-Stock Product Listing

**Difficulty:** Easy

**Industry Scenario:** An e-commerce storefront must show only products that are in stock, with names in upper case on the banner.

**Task:** Use a list comprehension to return upper-cased names of products whose stock is greater than 0.

**Sample Input:**
```python
[
    {'name': 'Laptop', 'stock': 5},
    {'name': 'Mouse', 'stock': 12},
    {'name': 'Webcam', 'stock': 0},
]
```

**Expected Output:**
```python
['LAPTOP', 'MOUSE']
```

**Concepts:** List comprehension, filtering, and transformation.

### 3.2 – Department-wise Salary Revision

**Difficulty:** Easy

**Industry Scenario:** HR approves a 10 percent raise for the Engineering department only.

**Task:** Use a dict comprehension to produce a mapping of employee name to revised salary (rounded to whole rupees) for Engineering employees.

**Sample Input:**
```python
{
    'Asha': {'dept': 'Eng', 'salary': 80000},
    'Ravi': {'dept': 'HR', 'salary': 50000},
    'Meena': {'dept': 'Eng', 'salary': 90000},
}
```

**Expected Output:**
```python
{'Asha': 88000, 'Meena': 99000}
```

**Concepts:** Dictionary comprehension, filtering dictionary entries, and value transformation.

### 3.3 – Suspicious IP Extraction from Server Logs

**Difficulty:** Intermediate

**Industry Scenario:** A security analyst wants the unique IP addresses that produced server errors (status 500 and above), and how many errors each caused.

**Task:** Parse log lines, then use a set comprehension for unique IPs and a dict comprehension for error counts.

**Sample Input:**
```python
[
    '10.0.0.1 GET /home 200',
    '10.0.0.2 POST /pay 500',
    '10.0.0.3 GET /cart 502',
    '10.0.0.2 GET /pay 503',
]
```

**Expected Output:**
```python
ips = ['10.0.0.2', '10.0.0.3']
counts = {'10.0.0.2': 2, '10.0.0.3': 1}
```

**Concepts:** Set comprehension, dictionary comprehension, log parsing, and filtering.

### 3.4 – Cinema Seat Availability Grid

**Difficulty:** Intermediate

**Industry Scenario:** A ticketing platform stores a seat map as a 2D list where 1 means booked and 0 means free. It must list free seats and show how full each row is.

**Task:** Use nested comprehensions to flatten the grid into free seat labels (row letter plus seat number) and compute row occupancy percentages. Use `zip(*grid)` for column occupancy.

**Sample Input:**
```python
grid = [
    [1, 0, 1],
    [0, 0, 1],
    [1, 1, 0],
]
```

**Expected Output:**
```python
free = ['A2', 'B1', 'B2', 'C3']
row_occupancy = [66.7, 33.3, 66.7]
```

**Concepts:** Nested comprehensions, 2D list processing, `enumerate()`, and `zip()`.

### 3.5 – Memory-Efficient Revenue Aggregation

**Difficulty:** Hard

**Industry Scenario:** A finance job crashed with an out-of-memory error while summing a million-row order file using a list comprehension. The fix was a generator expression.

**Task:** Generate 1,000,000 orders where amount = i % 2000. Compute the total of amounts above 1000 using:
1. A list comprehension.
2. A generator expression.

Measure peak memory with `tracemalloc` for both and report the difference.

**Sample Input:**
```python
n = 1_000_000
```

**Expected Output:**
```text
Total revenue (amount > 1000): 749250000
List comprehension peak memory : ~ 8 MB or more
Generator expression peak memory: < 0.1 MB
```

*Memory figures are indicative and depend on your machine.*

**Concepts:** List comprehension, generator expression, lazy evaluation, `tracemalloc`, and memory profiling.

## Project Structure

```text
t03-python-comprehensions/
│
├── README.md
│
├── t03-p01-in-stock-product-listing/
│   ├── README.md
│   ├── pyproject.toml
│   ├── requirements-dev.txt
│   └── src/
│       └── in_stock_products/
│           ├── __init__.py
│           └── listing.py
│
├── t03-p02-department-wise-salary-revision/
│   ├── README.md
│   ├── pyproject.toml
│   ├── requirements-dev.txt
│   └── src/
│       └── salary_revision/
│           ├── __init__.py
│           └── revision.py
│
├── t03-p03-suspicious-ip-extraction/
│   ├── README.md
│   ├── pyproject.toml
│   ├── requirements-dev.txt
│   └── src/
│       └── suspicious_ips/
│           ├── __init__.py
│           └── analyzer.py
│
├── t03-p04-cinema-seat-availability-grid/
│   ├── README.md
│   ├── pyproject.toml
│   ├── requirements-dev.txt
│   └── src/
│       └── cinema_seats/
│           ├── __init__.py
│           └── availability.py
│
└── t03-p05-memory-efficient-revenue-aggregation/
    ├── README.md
    ├── pyproject.toml
    ├── requirements-dev.txt
    └── src/
        └── revenue_aggregation/
            ├── __init__.py
            └── aggregation.py
```

## Development Tools

- Python 3.11+
- uv – Python project and environment management
- Black – Code formatting
- Ruff – Linting and formatting
- Mypy – Static type checking

## Code Quality Checks

Run the following commands from an individual problem directory:

```powershell
uv run --active python -m black .
uv run --active ruff format .
uv run --active ruff check .
uv run --active mypy --strict src
```

## Key Takeaways

By completing this topic, the learner gains practical experience in writing concise Python code using comprehensions, processing structured data, extracting unique records, handling 2D collections, and improving memory efficiency with generator expressions.

---

**Author:** Utakarsh Jain

---

# Topic 4: Python Functions

**Topic:** Functions  
**Repository:** Python Core & Object-Oriented Programming Workbook  
**Author:** Utakarsh Jain

## Overview

This topic focuses on Python functions, flexible function arguments, return values, first-class functions, closures, and decorators.

## Learning Objectives

- Understand function parameters and default arguments.
- Use keyword-only and variadic arguments.
- Return multiple values from functions.
- Work with `*args` and `**kwargs`.
- Understand first-class functions and closures.
- Implement decorators using `functools.wraps`.
- Apply retry mechanisms and TTL caching.

## Problems

| Problem | Title | Difficulty | Concepts |
|---|---|---|---|
| 4.1 | Forex Currency Converter | Easy | Default and keyword-only arguments |
| 4.2 | Patient BMI Screening | Easy | Tuple return values and validation |
| 4.3 | Multi-Channel Alert Dispatcher | Intermediate | `*args` and `**kwargs` |
| 4.4 | Composable Discount Rules Engine | Intermediate | First-class functions and closures |
| 4.5 | Resilient Exchange-Rate Client with Retry and Cache Decorators | Hard | Decorators, closures, retry and caching |

## Project Structure

```text
t04-python-functions/
│
├── README.md
│
├── t04-p01-forex-currency-converter/
│   ├── README.md
│   ├── pyproject.toml
│   ├── requirements-dev.txt
│   └── src/
│       └── forex_converter/
│
├── t04-p02-patient-bmi-screening/
│   ├── README.md
│   ├── pyproject.toml
│   ├── requirements-dev.txt
│   └── src/
│       └── bmi_screening/
│
├── t04-p03-multi-channel-alert-dispatcher/
│   ├── README.md
│   ├── pyproject.toml
│   ├── requirements-dev.txt
│   └── src/
│       └── alert_dispatcher/
│
├── t04-p04-composable-discount-rules-engine/
│   ├── README.md
│   ├── pyproject.toml
│   ├── requirements-dev.txt
│   └── src/
│       └── discount_engine/
│
└── t04-p05-resilient-exchange-rate-client/
    ├── README.md
    ├── pyproject.toml
    ├── requirements-dev.txt
    └── src/
        └── exchange_client/
```

## Development Environment

- Python 3.11+
- uv
- Black
- Ruff
- Mypy

## Code Quality Checks

Each problem is checked using:

```powershell
uv run --active python -m black .
uv run --active ruff format .
uv run --active ruff check .
uv run --active mypy --strict src
```

## Key Takeaways

This topic builds practical understanding of reusable functions and flexible APIs. It progresses from basic parameter handling to closures, decorators, retry logic, and caching patterns used in production applications.

---

**Author:** Utakarsh Jain


---

# Topic 5 - Python Modules

## Overview
This topic focuses on organizing Python code into reusable modules and packages, managing imports, designing public APIs, and loading modules dynamically.

## Problems Completed

### 5.1 - Signup Form Validators Module
**Folder:** `t05-p01-signup-form-validators-module`

- Created reusable email and password validation functions.
- Imported validators into the signup module.
- Returned combined validation results with error messages.

### 5.2 - Logistics Unit Conversion Module
**Folder:** `t05-p02-logistics-unit-conversion-module`

- Created module-level conversion constants.
- Implemented kilometre-to-mile and kilogram-to-pound conversions.
- Used the `if __name__ == "__main__":` guard.
- Supported both importing and command-line execution.

### 5.3 - E-Commerce Toolkit Package Layout
**Folder:** `t05-p03-e-commerce-toolkit-package-layout`

- Organized code into pricing and inventory sub-packages.
- Implemented GST, discount, and stock functions.
- Exposed `calculate_total` through the top-level `__init__.py`.
- Used relative imports and a public API.

### 5.4 - Payment Provider Loader from Configuration
**Folder:** `t05-p04-payment-provider-loader-from-configuration`

- Created separate Razorpay and Stripe provider modules.
- Used `importlib.import_module` for dynamic imports.
- Implemented configuration-driven provider loading.
- Created `ProviderNotFoundError` for unsupported providers.

### 5.5 - Fixing a Circular Import in a Banking Package
**Folder:** `t05-p05-fixing-circular-import-banking-package`

- Reproduced a circular import between account and transaction modules.
- Fixed it using shared types in `bank/types.py`.
- Implemented an alternative solution using `typing.TYPE_CHECKING` and string annotations.
- Compared both approaches and documented the preferred solution.

## Concepts Learned

- Creating reusable Python modules
- Module-level constants and functions
- `if __name__ == "__main__"` guard
- Python packages and sub-packages
- `__init__.py` and public APIs
- Absolute and relative imports
- Dynamic imports using `importlib`
- Configuration-driven module loading
- Circular import problems and solutions
- `typing.TYPE_CHECKING`
- Dependency direction and package design

## Development Tools

- Python 3.11+
- uv
- Black
- Ruff
- Mypy

## Code Quality

All five problems were checked using Black, Ruff, and strict Mypy checks where applicable. The intentionally broken circular-import example in Problem 5.5 is excluded from Mypy checks.



---

# Topic 6 - Virtual Environments and pip

## Overview

This topic focuses on Python environment management, dependency installation, reproducible builds, dependency conflict resolution, and supply-chain security.

## Project Structure

```text
t06-virtual-environments-and-pip/
│
├── t06-p01-new-developer-onboarding-environment/
├── t06-p02-reproducible-build-for-deployment/
├── t06-p03-separating-runtime-and-developer-dependencies/
├── t06-p04-resolving-a-dependency-conflict/
└── t06-p05-supply-chain-security-audit-and-hash-locked-install/
```

## Practical Exercises

### P01 – New Developer Onboarding Environment

**Objective:** Create an isolated Python environment and install project dependencies.

**Concepts practiced:**
- Creating virtual environments
- Activating and deactivating environments
- Installing packages using pip
- Managing dependencies with `requirements.txt`
- Verifying installed packages

**Tools:** Python, venv, pip

### P02 – Reproducible Build for Deployment

**Objective:** Recreate a Python environment using a dependency list and verify that both environments contain identical packages.

**Concepts practiced:**
- Capturing dependencies using `pip freeze`
- Installing dependencies from `requirements.txt`
- Creating multiple virtual environments
- Comparing installed package versions
- Reproducible environment setup

**Tools:** Python, pip, PowerShell

### P03 – Separating Runtime and Developer Dependencies

**Objective:** Separate application dependencies from development-only dependencies using `pyproject.toml`.

**Concepts practiced:**
- Python project configuration
- PEP 621 project metadata
- Runtime dependencies
- Optional development dependencies
- Installing local projects
- Installing optional dependency groups

**Tools:** Python, pip, setuptools, pytest, Ruff, mypy

### P04 – Resolving a Dependency Conflict

**Objective:** Identify and resolve incompatible package requirements between dependencies.

**Concepts practiced:**
- Dependency version conflicts
- Package version constraints
- Installing packages with `--no-deps`
- Managing constraints using `constraints.txt`
- Upgrading incompatible dependencies
- Validating dependencies using `pip check`

**Tools:** Python, pip, `constraints.txt`

### P05 – Supply Chain Security Audit and Hash-Locked Install

**Objective:** Audit dependencies for known vulnerabilities and create a reproducible installation using pinned versions and package hashes.

**Concepts practiced:**
- Dependency security auditing
- Generating hash-locked requirements
- SHA-256 package verification
- Installing dependencies with `--require-hashes`
- Auditing locked dependencies
- Continuous integration security checks

**Tools:** Python, pip, pip-tools, pip-audit, GitHub Actions

**Verification results:**
- No known vulnerabilities found during the dependency audit.
- Hash-locked installation completed successfully.
- `pip check` reported no broken requirements.

## Technologies and Tools

- Python 3.11
- pip
- venv
- uv
- requirements.txt
- pyproject.toml
- constraints.txt
- pip-tools
- pip-audit
- Git and GitHub Actions

## Key Learnings

1. Create and manage isolated Python environments.
2. Install and manage project dependencies.
3. Reproduce environments across different setups.
4. Separate runtime and development dependencies.
5. Identify and resolve dependency conflicts.
6. Audit dependencies for known security vulnerabilities.
7. Generate hash-locked dependency files.
8. Verify package integrity during installation.
9. Integrate dependency security checks into CI workflows.

## Conclusion

Successfully completed all five practical exercises covering Python virtual environments, package management, reproducible installations, dependency conflict resolution, and supply-chain security.


---

# Topic 7 - Object-Oriented Python: Class and Object

## Overview

This topic focuses on object-oriented programming in Python through practical industry-oriented exercises. It covers classes, objects, encapsulation, class and instance attributes, special methods, properties, custom exceptions, immutability, and operator overloading.

## Learning Objectives

- Create and manage classes and objects.
- Understand instance attributes and class attributes.
- Implement constructors and instance methods.
- Use special methods such as `__str__`, `__repr__`, `__eq__`, and `__hash__`.
- Apply class methods, static methods, and properties.
- Implement custom exceptions and validation.
- Design immutable value objects.
- Overload operators for domain-specific operations.

## Project Structure

```text
t07-oo-python-class-and-object/
│
├── .venv/
│
├── t07-p01-savings-account-basics/
├── t07-p02-employee-directory-record/
├── t07-p03-shopping-cart-with-shared-tax-configuration/
├── t07-p04-parking-lot-management/
├── t07-p05-money-value-object/
│
└── README.md
```

Each problem contains its own:

- `src/` package with implementation modules
- `main.py` for execution
- `pyproject.toml` for project and tool configuration
- `requirements.txt` for development dependencies
- `README.md` for problem documentation

A single shared `.venv` is maintained at the Topic 7 root.

## Exercises

### P01 – Savings Account Basics

Implemented an `Account` class supporting deposits and withdrawals.

**Concepts practiced:**
- Class and object creation
- Instance attributes
- Constructor initialization
- Instance methods
- Input validation and `ValueError`

### P02 – Employee Directory Record

Implemented an `Employee` class with employee details and readable object representations.

**Concepts practiced:**
- Instance attributes
- `__str__()` for user-friendly output
- `__repr__()` for developer-friendly representation
- Special methods

### P03 – Shopping Cart with Shared Tax Configuration

Implemented a `Cart` class with item management and tax calculations.

**Concepts practiced:**
- Class and instance attributes
- `@classmethod` factory method
- `@staticmethod` utility method
- Computed properties using `@property`
- Input validation

### P04 – Parking Lot Management

Implemented a parking lot system that tracks available slots, parked vehicles, and parking tickets.

**Concepts practiced:**
- Stateful object design
- Encapsulation
- Read-only properties
- Custom exceptions
- Dictionary-based ticket management
- Business rule enforcement

### P05 – Money Value Object for a Billing System

Implemented an immutable `Money` value object using Python's `Decimal` type.

**Concepts practiced:**
- Immutable objects using `@dataclass(frozen=True)`
- Operator overloading
- Currency validation
- Equality and ordering comparisons
- Hashing and dictionary/set compatibility
- Custom exceptions

## Environment Setup

Run these commands from the Topic 7 directory.

Activate the shared virtual environment:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install the development dependencies for an individual exercise:

```powershell
uv pip install -r .\t07-p01-savings-account-basics\requirements.txt
```

Each problem has its own `requirements.txt`. The same shared environment can be used for all exercises.

## Code Quality Tools

The exercises use:

- **Black** – Code formatting
- **Ruff** – Linting and formatting checks
- **Mypy** – Static type checking

Run checks for an individual problem from the Topic 7 root:

```powershell
uv run --active python -m black --check .\t07-p01-savings-account-basics
uv run --active ruff check .\t07-p01-savings-account-basics
uv run --active ruff format --check .\t07-p01-savings-account-basics
uv run --active mypy --strict .\t07-p01-savings-account-basics\src
```

Replace the problem folder with the exercise you want to check.

## Key Takeaways

By completing this topic, the exercises demonstrate how object-oriented Python can model real-world entities, protect internal state, enforce business rules, and provide reusable, maintainable implementations.

## Industry Skills Learned

- Financial transaction validation
- Employee record representation
- Shopping cart and tax calculation
- Parking resource and ticket management
- Safe currency arithmetic using immutable value objects

---

# Topic 8 - Inheritance in Python

## Overview

This topic covers inheritance and object-oriented design concepts in Python through five practical exercises. It focuses on code reuse, method overriding, cooperative multiple inheritance, composition, and the Template Method design pattern.

## Exercises

| Exercise | Problem | Concepts Covered |
|---|---|---|
| 8.1 | Vehicle Rental Pricing | Basic inheritance, `super()`, method overriding |
| 8.2 | Payroll for Engineers and Managers | Inheritance, extending parent functionality, method overriding |
| 8.3 | Hospital Billing Mixins | Multiple inheritance, cooperative mixins, MRO, `super()` |
| 8.4 | Alerts via Composition | Inheritance vs composition, reusable components |
| 8.5 | Insurance Premium Engine | Abstract classes, Template Method design pattern |

## Project Structure

```text
t08-inheritance/
├── t08-p01-vehicle-rental-pricing/
├── t08-p02-payroll-for-engineers-and-managers/
├── t08-p03-hospital-billing-mixins/
├── t08-p04-alerts-composition/
├── t08-p05-insurance-premium-template-method/
└── README.md
```

Each exercise contains:
- `src/` – Python package and implementation modules
- `main.py` – User-input-based program execution
- `pyproject.toml` – Project and tool configuration
- `requirements.txt` – Development dependencies
- `README.md` – Exercise-specific documentation

## Key Concepts

### Inheritance
Allows a child class to reuse and extend the functionality of a parent class.

### Method Overriding
Allows subclasses to provide their own implementation of inherited methods.

### `super()`
Provides access to methods from the next class in the method resolution order.

### Multiple Inheritance and MRO
Allows a class to inherit from multiple parent classes. Python's Method Resolution Order determines the sequence in which methods are resolved.

### Mixins
Small reusable classes that add specific functionality to other classes.

### Composition
Builds complex objects by combining independent components instead of relying entirely on inheritance.

### Abstract Base Classes
Define a common interface and require subclasses to implement specified methods.

### Template Method Design Pattern
Defines a reusable algorithm workflow in a base class while allowing subclasses to customize individual steps.

## Development Tools

- Python 3.11+
- uv
- Black
- Ruff
- Mypy

## Quality Checks

Run from the Topic 8 directory:

```powershell
uv run --active python -m black --check .
uv run --active ruff check .
uv run --active ruff format --check .
uv run --active mypy --strict .\t08-p01-vehicle-rental-pricing\src
uv run --active mypy --strict .\t08-p02-payroll-for-engineers-and-managers\src
uv run --active mypy --strict .\t08-p03-hospital-billing-mixins\src
uv run --active mypy --strict .\t08-p04-alerts-composition\src
uv run --active mypy --strict .\t08-p05-insurance-premium-template-method\src
```

## Learning Outcome

By completing these exercises, the learner gains practical experience in designing reusable class hierarchies, extending existing behavior, understanding multiple inheritance, choosing between inheritance and composition, and implementing structured workflows using abstract classes.

---

# Topic 9 · Polymorphism

## Overview

This topic covers polymorphism in Python through method overriding, duck typing, abstract base classes, strategy patterns, and dynamic registries.

The exercises demonstrate how different objects can share a common interface while providing their own implementations.

## Problems Completed

| No. | Problem | Difficulty | Concepts |
|---|---|---|---|
| 9.1 | Flooring Cost Estimator for Mixed Room Shapes | Intermediate | Method overriding, polymorphism |
| 9.2 | Checkout with Card, UPI and Wallet | Intermediate | Duck typing, polymorphism |
| 9.3 | Report Exporters Using ABC and a Factory | Intermediate | ABC, Factory Pattern |
| 9.4 | Airline Dynamic Pricing Strategies | Hard | Strategy Pattern, rule composition |
| 9.5 | Multi-Country Tax Calculators | Hard | Strategy Pattern, decorators, registry |

## Project Structure

```text
t09-polymorphism/
├── t09-p01-flooring-cost-estimator/
├── t09-p02-checkout-payment-methods/
├── t09-p03-report-exporters-factory/
├── t09-p04-airline-dynamic-pricing/
├── t09-p05-multi-country-tax-calculators/
└── README.md
```

## Key Concepts

### 1. Method Overriding
Different shape classes implement their own `area()` method while sharing a common interface.

### 2. Duck Typing
Different payment methods provide a common `pay()` operation without requiring a shared inheritance hierarchy.

### 3. Abstract Base Classes
Abstract classes define required methods for concrete implementations, as demonstrated by report exporters and tax policies.

### 4. Factory Pattern
The report exporter factory creates the appropriate exporter based on the requested file format.

### 5. Strategy Pattern
Independent pricing and tax strategies encapsulate business rules and can be composed or extended without changing the main calculation logic.

### 6. Decorators and Registries
Tax policies register themselves using `@register(region)`, allowing new regions to be added dynamically.

## Technologies and Tools

- Python 3.11+
- Object-Oriented Programming
- Abstract Base Classes
- Type Hints
- Decimal arithmetic
- Black
- Ruff
- Mypy

## Quality Checks

The exercises use the following tools for code quality and static type checking:

```powershell
uv run --active python -m black --check .
uv run --active ruff check .
uv run --active ruff format --check .
uv run --active mypy --strict .\src
```
---

# Topic 10 – Dataclasses

## Overview
This topic covers Python dataclasses and their use in building structured, maintainable data models. It explores default values, validation, immutability, serialization, and event-driven data structures.

## Learning Objectives
- Create data classes using `@dataclass`.
- Use `field(default_factory=...)` for safe mutable defaults.
- Validate data using `__post_init__()`.
- Define computed properties.
- Serialize dataclass objects using `asdict()`.
- Create modified copies using `dataclasses.replace()`.
- Build immutable, slotted, keyword-only dataclasses.
- Serialize and reconstruct typed events using a registry.

## Exercises

| Exercise | Description | Concepts |
|---|---|---|
| 10.1 | Retail Product Catalog Records | `frozen=True`, sorting, immutability |
| 10.2 | Patient Record with Safe Defaults | `field(default_factory=list)` |
| 10.3 | Order with Validated Line Items | `__post_init__()`, validation, properties |
| 10.4 | Application Configuration Loader | `fields()`, `asdict()`, `replace()`, JSON, logging |
| 10.5 | Event-Sourced Account with Typed Events | `frozen`, `slots`, `kw_only`, type registry, event replay |

## Project Structure

```text
t10-dataclasses/
├── t10-p01-retail-product-catalog/
├── t10-p02-patient-record-safe-defaults/
├── t10-p03-validated-order-line-items/
├── t10-p04-application-config-loader/
├── t10-p05-event-sourced-account/
└── README.md
```

Each exercise contains:
- `src/` – Python package and implementation
- `main.py` – executable demonstration
- `pyproject.toml` – project configuration
- `requirements.txt` – development tools
- `README.md` – exercise documentation

## Running an Exercise

Navigate to the required exercise folder and run:

```powershell
$env:PYTHONPATH = "src"
python main.py
```

## Code Quality Checks

Run these commands from an exercise folder:

```powershell
uv run --active python -m black --check .
uv run --active ruff check .
uv run --active ruff format --check .
uv run --active mypy --strict .\src
```

## Technologies and Tools
- Python 3.11+
- Dataclasses
- JSON
- Python Logging
- Black
- Ruff
- Mypy
- uv

## Key Takeaways
This topic demonstrates how dataclasses simplify data modeling while supporting safe defaults, validation, immutability, serialization, and event-based processing.

**Author:** Utakarsh Jain


---
# T11 – Exception Handling

## Overview
This topic covers Python exception handling techniques used to build reliable applications. It focuses on handling runtime failures, creating custom exceptions, ensuring cleanup, maintaining consistent API error responses, aggregating multiple errors, and rolling back completed operations.

## Problems

| Problem | Title | Concepts |
|---|---|---|
| T11-P01 | ATM Withdrawal Flow | try-except, ValueError, input validation |
| T11-P02 | Safe CSV Upload Processing | Custom exceptions, context managers, try-finally, cleanup |
| T11-P03 | Consistent API Error Responses | Exception hierarchy, exception chaining, logging, error contracts |
| T11-P04 | Bulk Customer Import with ExceptionGroup | ExceptionGroup, except*, batch validation |
| T11-P05 | Order Fulfillment with Rollback | Saga Pattern, compensating transactions, reverse-order rollback |

## Project Structure
```text
t11-exception-handling/
├── t11-p01-atm-withdrawal-flow/
├── t11-p02-safe-csv-upload/
├── t11-p03-consistent-api-error-responses/
├── t11-p04-bulk-customer-import/
├── t11-p05-order-fulfillment-saga/
└── README.md
```

## Tools and Requirements
- Python 3.11 or newer
- uv
- Black
- Ruff
- Mypy

## Code Quality Checks
Run the following commands from an individual problem folder:

```powershell
uv run --active python -m black --check .
uv run --active ruff check .
uv run --active ruff format --check .
uv run --active mypy --strict .\src
```

## Learning Outcomes
- Handle runtime errors using try-except.
- Define and raise custom exception classes.
- Guarantee resource cleanup using context managers and finally blocks.
- Chain exceptions using `raise from`.
- Log internal errors without exposing sensitive information to API clients.
- Aggregate multiple failures using ExceptionGroup and except*.
- Implement compensating transactions using the Saga Pattern.