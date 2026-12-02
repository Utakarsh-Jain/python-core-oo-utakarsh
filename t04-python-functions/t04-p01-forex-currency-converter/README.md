# 4.1 · Forex Currency Converter

**Difficulty:** Easy

## Industry Scenario
A travel-booking site shows prices in the traveller's currency and adds an optional service fee charged by the payment partner.

## Task
Write the function:

`convert(amount, from_cur='USD', to_cur='INR', rates=None, *, fee_pct=0.0)`

Use a default rate table where USD to INR is 83.0. The fee percentage must be keyword-only. Return the converted amount rounded to 2 decimal places.

## Sample Input
```python
convert(100)
convert(100, fee_pct=1.5)
```

## Sample Output
```text
8300.00
8175.50
```

## Concepts Used
- Default arguments
- Keyword-only arguments
- Function parameters
- Return values
- Currency conversion using dictionaries

## Execution
```powershell
uv run --active python src/forex_converter/converter.py
```