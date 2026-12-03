# P02 - Employee Directory Record

## Objective

Create an `Employee` class that provides readable and unambiguous string representations using Python's special methods `__str__` and `__repr__`.

## Project Structure

```text
t07-p02-employee-directory-record/
│
├── src/
│   └── employee/
│       ├── __init__.py
│       └── employee.py
│
├── main.py
├── pyproject.toml
├── requirements.txt
└── README.md
```

## Implementation

### Employee Class

Implemented the `Employee` class with the following attributes:

- `emp_id`: Employee identification number.
- `name`: Employee name.
- `dept`: Employee department.
- `salary`: Employee salary.

### Special Methods

**`__str__()`**

Returns a human-readable representation of the employee.

**`__repr__()`**

Returns a detailed, unambiguous representation containing all employee attributes, useful for debugging and development.

## Sample Execution

```text
Enter employee ID: 101
Enter employee name: Asha
Enter department: Engineering
Enter salary: 80000

Asha (101) - Engineering
Employee(emp_id=101, name='Asha', dept='Engineering', salary=80000)
```

## Setup and Execution

Activate the shared Topic 7 virtual environment from the topic root:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install exercise dependencies:

```powershell
uv pip install -r .\t07-p02-employee-directory-record\requirements.txt
```

Run from the exercise directory:

```powershell
$env:PYTHONPATH = "src"
python main.py
```

## Code Quality Checks

Run from the Topic 7 root:

```powershell
uv run --active python -m black --check .\t07-p02-employee-directory-record
uv run --active ruff check .\t07-p02-employee-directory-record
uv run --active ruff format --check .\t07-p02-employee-directory-record
uv run --active mypy --strict .\t07-p02-employee-directory-record\src
```

## Concepts Practiced

- Classes and objects
- Instance attributes
- Python special methods
- `__str__()` and `__repr__()`
- Human-readable object representation
- Debugging-friendly representations

## Industry Skill Learned

Understanding the difference between user-friendly and developer-friendly object representations, making employee records easier to display, inspect, and debug.