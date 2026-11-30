
# P01 - Electricity Bill by Tariff Slabs

## Problem Statement

Calculate a household electricity bill based on the number of units consumed using predefined tariff slabs.

## Tariff Structure

| Units | Rate |
|---|---:|
| First 100 units | Free |
| Next 100 units | ₹2.50 per unit |
| Above 200 units | ₹4.00 per unit |

Fixed monthly charge: ₹50.00

## Requirements

- Read electricity units from user input.
- Calculate energy charges using if/elif.
- Add the fixed monthly charge.
- Display a formatted bill.
- Reject negative units.

## Project Structure

```text
t01-p01-electricity-bill-by-tariff-slabs/
├── README.md
├── pyproject.toml
├── requirements-dev.txt
└── src/
    └── electricity_bill/
        ├── __init__.py
        └── billing.py
```

## Setup

Python 3.11 or above is required.

Development dependencies are installed in the shared Topic 1 virtual environment.

From the Topic 1 directory:

```powershell
uv pip install --python .venv/Scripts/python.exe -r t01-p01-electricity-bill-by-tariff-slabs/requirements-dev.txt
```

## Run

From the Topic 1 directory:

```powershell
uv run --python .venv/Scripts/python.exe python t01-p01-electricity-bill-by-tariff-slabs/src/electricity_bill/billing.py
```

## Sample Input

```text
Units consumed: 250
```

## Sample Output

```text
Units: 250
Energy charge: 450.00
Fixed charge: 50.00
Total payable: 500.00
```

## Development Checks

```powershell
uv run --python .venv/Scripts/python.exe ruff check .
uv run --python .venv/Scripts/python.exe black --check .
uv run --python .venv/Scripts/python.exe mypy src
```
