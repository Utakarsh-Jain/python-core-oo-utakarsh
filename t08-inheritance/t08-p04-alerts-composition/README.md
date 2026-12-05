# P04 – Escaping Class Explosion: Alerts via Composition

## Overview

An alerting system demonstrating the difference between inheritance and composition. The project first implements alert channels and priorities using separate inheritance-based classes, then refactors the design to combine independent channel and priority objects.

Both implementations produce the same output for the sample scenarios.

## Project Structure

```text
t08-p04-alerts-composition/
├── src/
│   └── alerts/
│       ├── __init__.py
│       ├── composition.py
│       └── inheritance.py
├── main.py
├── pyproject.toml
├── requirements.txt
└── README.md
```

## 1. Inheritance Implementation

The inheritance version uses a common `InheritanceAlert` parent class and six concrete classes:

- `NormalEmailAlert`
- `UrgentEmailAlert`
- `NormalSmsAlert`
- `UrgentSmsAlert`
- `NormalSlackAlert`
- `UrgentSlackAlert`

Each class represents a specific combination of notification channel and priority.

## 2. Composition Implementation

The composition version separates channel and priority into independent objects.

### Channel classes

- `EmailChannel`
- `SmsChannel`
- `SlackChannel`

### Priority classes

- `Normal`
- `Urgent`

### Alert class

`Alert(channel, priority)` combines the selected channel and priority objects at runtime.

Its `send(message)` method generates the formatted alert.

## Sample Execution

The same scenarios are executed using both implementations.

```python
Alert(channel=SmsChannel(), priority=Urgent()).send("Disk full")
Alert(channel=EmailChannel(), priority=Normal()).send("Weekly report")
```

Output:

```text
Inheritance results:
SMS[URGENT]: Disk full
EMAIL[NORMAL]: Weekly report

Composition results:
SMS[URGENT]: Disk full
EMAIL[NORMAL]: Weekly report

Both implementations produce the same results: True
```

## Trade-off: Inheritance vs Composition

| Inheritance | Composition |
|---|---|
| Creates separate classes for combinations | Combines independent objects |
| Class count grows with each new combination | New channels and priorities can be added independently |
| Can create a complicated class hierarchy | Easier to extend and maintain |
| Behavior is tied to subclasses | Behavior is assembled at runtime |

## Setup and Execution

Run these commands from the `t08-inheritance` directory.

Install dependencies:

```powershell
uv pip install -r .\t08-p04-alerts-composition\requirements.txt
```

Navigate to the project:

```powershell
cd .\t08-p04-alerts-composition
```

Set the Python module path and run:

```powershell
$env:PYTHONPATH = "src"
python main.py
```

## Quality Checks

Run from the `t08-inheritance` directory:

```powershell
uv run --active python -m black --check .\t08-p04-alerts-composition
uv run --active ruff check .\t08-p04-alerts-composition
uv run --active ruff format --check .\t08-p04-alerts-composition
uv run --active mypy --strict .\t08-p04-alerts-composition\src
```

## Concepts Learned

- Inheritance and class hierarchies
- Composition
- Separating independent responsibilities
- Reusing objects
- Refactoring without changing observable behavior
- Comparing design trade-offs

## Industry Skill

Recognizing class explosion and refactoring inheritance-heavy designs into flexible composition-based systems.

**Author:** Utakarsh Jain