
# P03 - Normalizing Vendor Price Feeds

## Problem Statement

Normalize vendor prices received in different data types into Decimal values.

## Requirements

- Accept integer, float, string or None.
- Remove spaces and commas from string prices.
- Convert valid prices into Decimal.
- Format prices to two decimal places.
- Return None for missing prices.
- Raise TypeError for unsupported data types.

## Run

From the Topic 1 directory:

```powershell
uv run --active python t01-p03-normalizing-vendor-price-feeds/src/vendor_price/normalize.py
```

## Sample Input

```text
499
499.5
1,299.00
79
None
```

## Expected Function Output

```python
[
    Decimal("499.00"),
    Decimal("499.50"),
    Decimal("1299.00"),
    Decimal("79.00"),
    None
]
```

## Development Checks

```powershell
uv run --active ruff check t01-p03-normalizing-vendor-price-feeds/src
uv run --active ruff format --check t01-p03-normalizing-vendor-price-feeds/src
uv run --active ruff check t01-p03-normalizing-vendor-price-feeds/src --select ANN
```
