# P05 – Money Value Object for a Billing System

## Objective

Implement an immutable `Money` value object for a billing system using Python's `Decimal` type.

The implementation prevents unsafe arithmetic between different currencies and supports arithmetic operations, comparisons, hashing, and readable object representations.

## Project Structure

```text
t07-p05-money-value-object/
│
├── src/
│   └── money/
│       ├── __init__.py
│       └── money.py
│
├── main.py
├── pyproject.toml
├── requirements.txt
└── README.md
```

## Implementation

### Money Class

The `Money` class represents a monetary amount and its currency.

It contains:

- `amount`: Monetary value stored as a `Decimal`.
- `currency`: Currency code stored as a string.

The class uses `@dataclass(frozen=True, eq=False)` to prevent modification of its attributes while providing custom equality and hashing behavior.

### Supported Special Methods

| Method | Purpose |
|---|---|
| `__add__()` | Adds two Money objects with matching currencies |
| `__sub__()` | Subtracts two Money objects with matching currencies |
| `__mul__()` | Multiplies a Money object by an integer |
| `__eq__()` | Checks equality of amount and currency |
| `__lt__()` | Compares amounts in the same currency |
| `__hash__()` | Enables use in sets and dictionary keys |
| `__repr__()` | Returns a developer-friendly representation |

### Custom Exception

`CurrencyMismatchError` is raised when arithmetic or ordering comparisons are attempted between different currencies.

### Immutability

The `@dataclass(frozen=True)` decorator prevents reassignment of object attributes after initialization.

### Validation

- Amount must be a `Decimal`.
- Currency cannot be empty.
- Arithmetic between different currencies is rejected.
- Multiplication accepts integers only.

## Sample Execution

Example:

```python
from decimal import Decimal

a = Money(Decimal("100.00"), "INR")
b = Money(Decimal("50.50"), "INR")

print(a + b)
print(a * 3)
print(sorted([a, b]))
```

Expected output:

```text
Money(150.50, 'INR')
Money(300.00, 'INR')
[Money(50.50, 'INR'), Money(100.00, 'INR')]
```

### Currency Mismatch Example

```python
usd = Money(Decimal("1"), "USD")
inr = Money(Decimal("100.00"), "INR")

print(usd + inr)
```

This raises `CurrencyMismatchError` because the two values use different currencies.

### Set and Dictionary Compatibility

Money objects can be used as set elements and dictionary keys because they implement `__eq__()` and `__hash__()` consistently.

```python
amounts = {
    Money(Decimal("100.00"), "INR"),
    Money(Decimal("50.50"), "INR")
}

billing_records = {
    Money(Decimal("100.00"), "INR"): "Invoice A"
}
```

## Setup and Execution

Activate the shared Topic 7 virtual environment from the Topic 7 root:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install dependencies:

```powershell
uv pip install -r .\t07-p05-money-value-object\requirements.txt
```

Run from the problem directory:

```powershell
cd .\t07-p05-money-value-object
$env:PYTHONPATH = "src"
python main.py
```

The program accepts user input for currency, monetary amounts, and multiplication factor.

## Code Quality Checks

Run from the Topic 7 root:

```powershell
uv run --active python -m black --check .\t07-p05-money-value-object
uv run --active ruff check .\t07-p05-money-value-object
uv run --active ruff format --check .\t07-p05-money-value-object
uv run --active mypy --strict .\t07-p05-money-value-object\src
```

## Concepts Practiced

- Python `Decimal` for precise monetary values
- Frozen dataclasses
- Immutable value objects
- Operator overloading
- Special methods and Python data model
- Equality and ordering
- Hashing and collection compatibility
- Custom exception handling

## Industry Skill Learned

Designing safe and immutable domain value objects, overloading operators, and enforcing currency rules to prevent invalid financial calculations in billing systems.

## Author

**Utakarsh Jain**