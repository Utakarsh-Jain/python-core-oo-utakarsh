# P03 – Audit, Timestamp and Soft-Delete Mixins for Hospital Billing

## Overview

A Python hospital billing model demonstrating cooperative multiple inheritance using mixins. The invoice combines audit, timestamp, and soft-delete behaviors while reusing a common base model.

## Project Structure

```text
t08-p03-hospital-billing-mixins/
├── src/
│   └── billing/
│       ├── __init__.py
│       ├── base.py
│       ├── invoice.py
│       └── mixins.py
├── main.py
├── pyproject.toml
├── requirements.txt
└── README.md
```

## Classes and Functionality

### Base

- Provides the common `save()` persistence operation.
- Maintains the shared log used to record processing steps.

### AuditMixin

- Records the beginning of an audit operation.
- Calls `super().save()` to continue the processing chain.

### TimestampMixin

- Records the timestamp processing step.
- Calls `super().save()` to continue the processing chain.

### SoftDeleteMixin

- Records the soft-delete check.
- Calls `super().save()` to continue the processing chain.

### Invoice

- Combines `AuditMixin`, `TimestampMixin`, `SoftDeleteMixin`, and `Base`.
- Stores the invoice ID.
- Initializes the shared processing log.
- Uses the cooperative `save()` methods through Python's MRO.

## Sample Execution

Input:

```python
inv = Invoice(invoice_id=77)
inv.save()
print([c.__name__ for c in Invoice.__mro__])
print(inv.log)
```

Output:

```text
['Invoice', 'AuditMixin', 'TimestampMixin', 'SoftDeleteMixin', 'Base', 'object']
['audit:begin', 'timestamp:set', 'softdelete:check', 'base:persisted']
```

## Setup and Execution

Run these commands from the `t08-inheritance` directory.

Install dependencies:

```powershell
uv pip install -r .\t08-p03-hospital-billing-mixins\requirements.txt
```

Navigate to the project:

```powershell
cd .\t08-p03-hospital-billing-mixins
```

Set the Python module path and run:

```powershell
$env:PYTHONPATH = "src"
python main.py
```

Enter an invoice ID when prompted.

## Quality Checks

Run from the `t08-inheritance` directory:

```powershell
uv run --active python -m black --check .\t08-p03-hospital-billing-mixins
uv run --active ruff check .\t08-p03-hospital-billing-mixins
uv run --active ruff format --check .\t08-p03-hospital-billing-mixins
uv run --active mypy --strict .\t08-p03-hospital-billing-mixins\src
```

## Concepts Learned

- Multiple inheritance
- Cooperative mixins
- `super()` in multiple inheritance
- Method Resolution Order (MRO)
- Shared behavior through mixins
- Extending framework-style base models

## Industry Skill

Designing reusable model behaviors for audit logging, timestamps, and soft deletion, similar to patterns used in Django-style frameworks.

**Author:** Utakarsh Jain