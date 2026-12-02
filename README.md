# Topic 4: Python Functions

**Topic:** Functions  
**Repository:** Python Core & Object-Oriented Programming Workbook  
**Author:** Utakarsh Jain

## Overview

This topic focuses on Python functions, flexible function arguments, return values, first-class functions, closures, and decorators.

## Learning Objectives

- Understand function parameters and default arguments.
- Use keyword-only and variadic arguments.
- Return multiple values from functions.
- Work with `*args` and `**kwargs`.
- Understand first-class functions and closures.
- Implement decorators using `functools.wraps`.
- Apply retry mechanisms and TTL caching.

## Problems

| Problem | Title | Difficulty | Concepts |
|---|---|---|---|
| 4.1 | Forex Currency Converter | Easy | Default and keyword-only arguments |
| 4.2 | Patient BMI Screening | Easy | Tuple return values and validation |
| 4.3 | Multi-Channel Alert Dispatcher | Intermediate | `*args` and `**kwargs` |
| 4.4 | Composable Discount Rules Engine | Intermediate | First-class functions and closures |
| 4.5 | Resilient Exchange-Rate Client with Retry and Cache Decorators | Hard | Decorators, closures, retry and caching |

## Project Structure

```text
t04-python-functions/
│
├── README.md
│
├── t04-p01-forex-currency-converter/
│   ├── README.md
│   ├── pyproject.toml
│   ├── requirements-dev.txt
│   └── src/
│       └── forex_converter/
│
├── t04-p02-patient-bmi-screening/
│   ├── README.md
│   ├── pyproject.toml
│   ├── requirements-dev.txt
│   └── src/
│       └── bmi_screening/
│
├── t04-p03-multi-channel-alert-dispatcher/
│   ├── README.md
│   ├── pyproject.toml
│   ├── requirements-dev.txt
│   └── src/
│       └── alert_dispatcher/
│
├── t04-p04-composable-discount-rules-engine/
│   ├── README.md
│   ├── pyproject.toml
│   ├── requirements-dev.txt
│   └── src/
│       └── discount_engine/
│
└── t04-p05-resilient-exchange-rate-client/
    ├── README.md
    ├── pyproject.toml
    ├── requirements-dev.txt
    └── src/
        └── exchange_client/
```

## Development Environment

- Python 3.11+
- uv
- Black
- Ruff
- Mypy

## Code Quality Checks

Each problem is checked using:

```powershell
uv run --active python -m black .
uv run --active ruff format .
uv run --active ruff check .
uv run --active mypy --strict src
```

## Key Takeaways

This topic builds practical understanding of reusable functions and flexible APIs. It progresses from basic parameter handling to closures, decorators, retry logic, and caching patterns used in production applications.

---

**Author:** Utakarsh Jain
