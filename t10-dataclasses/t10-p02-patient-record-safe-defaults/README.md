# Patient Record with Safe Defaults

## Overview
A simple patient record implementation using Python dataclasses. It demonstrates how `field(default_factory=list)` prevents multiple patient objects from sharing the same mutable list.

## Features
- Uses `@dataclass` to define patient records.
- Stores patient name, age, and allergies.
- Uses `field(default_factory=list)` for safe default values.
- Demonstrates independent allergy lists for different patients.

## Project Structure
```text
t10-p02-patient-record-safe-defaults/
├── src/
│   └── patient/
│       ├── __init__.py
│       └── record.py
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
Patient(name='Asha', age=34, allergies=['penicillin'])
[]
```

## Key Concept
`field(default_factory=list)` creates a new empty list for each `Patient` instance, avoiding the mutable default argument problem.

## Technologies
- Python 3.11+
- Dataclasses
- Black
- Ruff
- Mypy