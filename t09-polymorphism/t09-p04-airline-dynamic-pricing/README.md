# 9.4 · Airline Dynamic Pricing Strategies

## Overview
An airline dynamic pricing system that applies multiple fare adjustment rules using the Strategy Design Pattern.

## Features
- `PricingStrategy` abstract base class defines the common pricing interface.
- `LastMinute` applies a 40% surcharge when departure is within 7 days.
- `EarlyBird` applies a 15% discount when departure is more than 60 days away.
- `Loyalty` applies a 5% discount for Gold-tier customers.
- `price()` applies strategies in the exact order provided.
- Strategies can be added or removed independently without changing the pricing calculator.

## Project Structure

```text
t09-p04-airline-dynamic-pricing/
├── src/
│   └── pricing/
│       ├── __init__.py
│       ├── base.py
│       ├── strategies.py
│       └── calculator.py
├── main.py
├── pyproject.toml
├── requirements.txt
└── README.md
```

## Run

From the problem directory:

```powershell
$env:PYTHONPATH = "src"
python main.py
```

## Sample Input

```text
Enter base fare: 5000
Enter days to departure: 3
Enter loyalty tier: gold
```

## Expected Output

```text
Final ticket price: 6650.00
```

## Pricing Calculation

1. Base fare: ₹5,000
2. EarlyBird: skipped because departure is within 7 days.
3. LastMinute: ₹5,000 × 1.40 = ₹7,000
4. Loyalty: ₹7,000 × 0.95 = ₹6,650

## Concepts Practiced
- Strategy Design Pattern
- Abstract Base Classes
- Method overriding
- Runtime polymorphism
- Rule composition
- Type hints and exception handling

**Author:** Utakarsh Jain