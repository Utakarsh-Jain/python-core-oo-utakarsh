# T11-P04 – Bulk Customer Import with ExceptionGroup

## Overview
Implements bulk customer record validation using Python's `ExceptionGroup`. Instead of stopping at the first invalid record, the importer collects all validation errors and reports them together.

## Features
- Validates customer IDs and ages.
- Imports valid customer records.
- Collects multiple validation errors.
- Raises an `ExceptionGroup` after processing all records.
- Handles `ValueError` and `KeyError` separately using `except*`.
- Displays successfully imported customer IDs even when other records fail.
- Requires Python 3.11 or newer.

## Project Structure
```text
t11-p04-bulk-customer-import/
├── src/
│   └── customer_import/
│       ├── __init__.py
│       └── processor.py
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

Enter the number of customer records, customer IDs, and ages when prompted. Leave age blank to simulate a missing age field.

## Sample Output
```text
imported ids: [1]
ValueError group: ['id 2: age must be >= 0', 'id 4: age must be int']
KeyError group: ['id 3: missing age']
```

## Concepts Covered
- Exception handling
- ExceptionGroup
- `except*` clauses
- Custom validation
- Batch processing
- Aggregating multiple errors