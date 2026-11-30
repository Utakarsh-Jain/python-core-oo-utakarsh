
# P04 - Type-Safe Courier Rate Calculator

## Problem Statement

Calculate courier delivery charges using service type, weight, delivery zone and insurance.

## Requirements

- Support standard and express services.
- Support local and national delivery zones.
- Validate positive package weight.
- Apply national zone multiplier of 1.5.
- Apply 2% additional insurance charge.
- Return the result as Decimal.
- Use Literal type hints for service and zone.

## Pricing Rules

- Standard = 40 + (12 * weight)
- Express = 90 + (20 * weight)
- National = Cost * 1.5
- Insurance = Cost * 1.02

## Run

From the Topic 1 directory:

```powershell
uv run --active python t01-p04-type-safe-courier-rate-calculator/src/courier_rate/calculator.py
```

## Sample Input

```text
Service (standard/express): standard
Weight in kg: 2
Zone (local/national): local
Insurance required? (yes/no): no
```

## Expected Output

```text
Courier cost: 64.00
```

## Development Checks

```powershell
uv run --active ruff check t01-p04-type-safe-courier-rate-calculator/src
uv run --active ruff format --check t01-p04-type-safe-courier-rate-calculator/src
uv run --active ruff check t01-p04-type-safe-courier-rate-calculator/src --select ANN
```
