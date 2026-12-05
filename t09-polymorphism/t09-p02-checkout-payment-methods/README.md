# 9.2 – Checkout with Card, UPI and Wallet

## Objective

Implement a checkout system supporting multiple payment methods using duck typing. The checkout function should work with different payment objects without checking their types or requiring changes when new payment methods are added.

## Project Structure

```text
t09-p02-checkout-payment-methods/
├── src/
│   └── payments/
│       ├── __init__.py
│       ├── methods.py
│       └── checkout.py
├── main.py
├── pyproject.toml
├── requirements.txt
└── README.md
```

## Implementation

### CardPayment
- Accepts a card number.
- Applies a 2% transaction fee.
- Displays only the last four digits of the card number.

### UpiPayment
- Accepts a UPI ID.
- Processes payment without an additional fee.

### WalletPayment
- Accepts an initial wallet balance.
- Deducts the payment amount from the balance.
- Raises a `ValueError` if the balance is insufficient.

### checkout()
- Accepts a list of payment method objects and an amount.
- Calls `pay(amount)` on each object.
- Uses duck typing without explicit payment-type checks.

## Sample Input

```python
methods = [
    CardPayment("1234"),
    UpiPayment("asha@upi"),
    WalletPayment(balance=700),
]

checkout(methods, 500)
```

## Expected Output

```text
Card ****1234 charged 500.00 (fee 10.00)
UPI asha@upi paid 500.00 (fee 0.00)
Wallet debited 500.00 (balance left 200.00)
```

## Run

From this problem's directory:

```powershell
$env:PYTHONPATH = "src"
python main.py
```

Enter the sample values:

```text
1234
asha@upi
700
500
```

## Quality Checks

Run from the Topic 9 directory:

```powershell
uv run --active python -m black --check .\t09-p02-checkout-payment-methods
uv run --active ruff check .\t09-p02-checkout-payment-methods
uv run --active ruff format --check .\t09-p02-checkout-payment-methods
uv run --active mypy --strict .\t09-p02-checkout-payment-methods\src
```

## Concepts Covered

- Polymorphism
- Duck typing
- Open-Closed Principle
- Independent payment implementations
- Reusable checkout logic