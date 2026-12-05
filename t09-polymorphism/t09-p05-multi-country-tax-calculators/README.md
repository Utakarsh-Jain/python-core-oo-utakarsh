# 9.5 · Multi-Country Tax Calculators

## Overview
A multi-country tax calculation system for a global SaaS company using the Strategy Design Pattern and a registry decorator.

The project reuses the `Money` value object from Topic 7.

## Features
- `TaxPolicy` abstract base class defines the common tax calculation interface.
- `IndiaTax` applies 18% GST.
- `UaeTax` applies 5% VAT.
- `CaliforniaTax` applies 7.25% state sales tax.
- `@register(region)` decorator dynamically registers tax policies.
- `tax_for()` retrieves and applies the registered policy.
- `UnknownRegionError` handles unsupported regions.
- Tax calculations use `Decimal` for monetary precision.

## Project Structure

```text
t09-p05-multi-country-tax-calculators/
├── src/
│   └── tax/
│       ├── __init__.py
│       ├── base.py
│       ├── registry.py
│       ├── policies.py
│       └── calculator.py
├── main.py
├── pyproject.toml
├── requirements.txt
└── README.md
```

## Run

From the problem directory:

```powershell
$env:PYTHONPATH = "src;..\..\t07-oo-python-class-and-object\t07-p05-money-value-object\src"
python main.py
```

## Sample Output

```text
Money(180.00, 'INR')
Money(50.00, 'AED')
Money(72.50, 'USD')
Unknown tax region: UK
```

## Supported Tax Regions

| Region | Tax Type | Rate |
|---|---|---:|
| IN | GST | 18% |
| AE | VAT | 5% |
| US-CA | State Sales Tax | 7.25% |

## Concepts Practiced
- Strategy Design Pattern
- Abstract Base Classes
- Method overriding
- Decorators
- Dynamic registry
- Decimal arithmetic
- Custom exceptions
- Reusing packages across projects

**Author:** Utakarsh Jain