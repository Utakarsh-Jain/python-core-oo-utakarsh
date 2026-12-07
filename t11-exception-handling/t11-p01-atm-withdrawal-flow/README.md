# ATM Withdrawal Flow

## Overview
A simple ATM withdrawal implementation demonstrating Python exception handling. It handles invalid numeric input and insufficient account balances without crashing the program.

## Features
- Converts withdrawal input into an integer.
- Handles non-numeric input using `except ValueError`.
- Checks whether the requested withdrawal exceeds the available balance.
- Uses `try`, `except`, and `else` for deliberate error handling.
- Displays friendly messages for successful and unsuccessful withdrawals.

## Project Structure
```text
t11-p01-atm-withdrawal-flow/
├── src/
│   └── atm/
│       ├── __init__.py
│       └── withdrawal.py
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

## Sample Cases

| Balance | Withdrawal input | Result |
|---:|---|---|
| 2000 | `500` | Dispensed 500. Balance: 1500 |
| 2000 | `abc` | Please enter a valid number |
| 2000 | `2500` | Insufficient funds. Balance: 2000 |

## Key Concepts
- `try`: Executes code that may raise an exception.
- `except ValueError`: Handles invalid numeric input.
- `else`: Executes when the `try` block completes successfully.
- Specific exception handling instead of a bare `except`.

## Technologies
- Python 3.11+
- Exception Handling
- Black
- Ruff
- Mypy 