# Multi-Warehouse Stock Consolidation

## Problem Statement

Merge inventory dictionaries from two warehouses by summing quantities for matching SKUs. Identify products whose consolidated stock is at or below a specified reorder level and return their SKUs in sorted order.

## Industry Scenario

A retailer maintains stock counts per SKU across two warehouses. The inventory system needs a consolidated stock report and a list of products that require reordering.

## Requirements

- Accept two warehouse inventory dictionaries.
- Merge both dictionaries.
- Sum quantities for matching SKUs.
- Preserve SKUs that exist in only one warehouse.
- Identify SKUs with quantities at or below the reorder level.
- Return low-stock SKUs in sorted order.

## Sample Input

```python
wh_a = {"SKU1": 10, "SKU2": 0, "SKU3": 5}
wh_b = {"SKU1": 4, "SKU3": 2, "SKU4": 9}
reorder_level = 7
```

## Sample Output

```text
Merged stock: {'SKU1': 14, 'SKU2': 0, 'SKU3': 7, 'SKU4': 9}
Low stock: ['SKU2', 'SKU3']
```

## Concepts Used

- Python Dictionaries
- Dictionary merging
- `dict.get()`
- Dictionary iteration
- Sorting with `sorted()`
- Dictionary copying

## Industry Skill Learned

Understanding dictionary-based inventory consolidation, combining stock quantities using `dict.get()`, and generating sorted low-stock reports. `collections.Counter` is another useful tool for counting and combining inventory quantities.

## Technologies

- Python 3.11+
- uv
- Ruff
- Mypy

## Execution

Run from the Topic 2 directory:

```bash
uv run --active python t02-p03-multi-warehouse-stock-consolidation/src/stock_consolidation/inventory.py
```
