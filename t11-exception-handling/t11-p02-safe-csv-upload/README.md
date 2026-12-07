# T11-P02 – Safe CSV Upload Processing

## Overview
Processes payment records from a CSV file while handling invalid rows independently. Uses a custom exception and guaranteed cleanup.

## Features
- Reads CSV files using Python's `csv` module.
- Processes valid payment amounts.
- Records invalid rows with their line numbers and error messages.
- Uses `InvalidAmountError` for invalid amounts.
- Uses a context manager to close the file safely.
- Uses `try/finally` to remove the temporary lock file.

## Project Structure
```text
t11-p02-safe-csv-upload/
├── src/
│   └── payments/
│       ├── __init__.py
│       └── processor.py
├── main.py
├── pyproject.toml
└── requirements.txt
```

## Run
```powershell
$env:PYTHONPATH = "src"
python main.py
```

Enter the CSV file path when prompted.

## Sample CSV
```csv
id,amount
1,100
2,abc
3,300
```

## Expected Output
```text
{'processed': 2, 'failed': [(3, 'invalid amount: abc')], 'total': 400}
```

## Concepts Covered
- Exception handling
- Custom exceptions
- Exception chaining
- Context managers
- `try/finally` cleanup
- CSV processing