# T05-P02 — Logistics Unit Conversion Module

## Problem
Create a reusable module for converting kilometers to miles and kilograms to pounds.

## Features
- `km_to_miles(kilometers)` converts kilometers to miles.
- `kg_to_lb(kilograms)` converts kilograms to pounds.
- Module-level constants store conversion factors.
- The `main()` function runs only when the module is executed directly.

## Run

From this problem folder:

```powershell
$env:PYTHONPATH = "src"
uv run --active python -m logistics.units 5 km
```

Output:

```text
3.11 miles
```

For weight conversion:

```powershell
uv run --active python -m logistics.units 5 kg
```

Output:

```text
11.02 lb
```

## Concepts
- Python modules and packages
- Module-level constants
- Importing reusable functions
- `if __name__ == "__main__"` guard
- Command-line arguments
