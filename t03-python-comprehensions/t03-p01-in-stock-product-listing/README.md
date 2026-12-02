# 3.1 · In-Stock Product Listing

**Difficulty:** Easy

## Industry Scenario
An e-commerce storefront must show only products that are in stock, with names in upper case on the banner.

## Task
Use a list comprehension to return upper-cased names of products whose stock is greater than 0.

## Sample Input
```python
[
    {"name": "Laptop", "stock": 5},
    {"name": "Mouse", "stock": 12},
    {"name": "Webcam", "stock": 0},
]
```

## Sample Output
```python
["LAPTOP", "MOUSE"]
```

## Concept Used
- List comprehension
- Filtering and transforming records
- Type hints with TypedDict

## Execution
```powershell
uv run --active python src/in_stock_products/listing.py
```