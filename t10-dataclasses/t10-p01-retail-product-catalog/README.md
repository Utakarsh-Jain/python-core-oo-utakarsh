# Retail Product Catalog

## Overview
A simple retail product catalog using Python dataclasses. The `Product` class is immutable and stores product SKU, name, and price.

## Features
- Uses `@dataclass(frozen=True)` to create immutable product records.
- Stores SKU, product name, and price.
- Sorts products by price.
- Demonstrates `FrozenInstanceError` when attempting to modify a product.

## Project Structure
```text
t10-p01-retail-product-catalog/
├── src/
│   └── catalog/
│       ├── __init__.py
│       └── product.py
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
['Cable', 'Mouse', 'Keyboard']
FrozenInstanceError: cannot assign to field 'price'
```

## Technologies
- Python 3.11+
- Dataclasses
- Black
- Ruff
- Mypy