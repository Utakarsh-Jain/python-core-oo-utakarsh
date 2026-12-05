# Order with Validated Line Items

## Overview
A simple order management implementation using Python dataclasses. It validates line item data during object initialization and calculates the order total through a computed property.

## Features
- Uses dataclasses for `LineItem` and `Order`.
- Validates that quantity is positive.
- Rejects negative unit prices.
- Uses `__post_init__()` for initialization-time validation.
- Calculates the order total using the `total` property.

## Project Structure
```text
t10-p03-validated-order-line-items/
├── src/
│   └── orders/
│       ├── __init__.py
│       └── models.py
├── main.py
├── pyproject.toml
├── requirements.txt
└── README.md
```

## Run
```powershell
$env:PYTHONPATH = "src"
python main.py
```

## Sample Output
```text
1148.0
ValueError: qty must be positive for sku P2
```

## Key Concepts
- `__post_init__()` performs validation immediately after dataclass initialization.
- `@property` provides a computed order total.
- Invalid line items raise `ValueError`.

## Technologies
- Python 3.11+
- Dataclasses
- Black
- Ruff
- Mypy