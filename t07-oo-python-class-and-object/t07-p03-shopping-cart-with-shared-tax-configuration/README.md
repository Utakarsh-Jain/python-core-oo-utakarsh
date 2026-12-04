# P03 - Shopping Cart with Shared Tax Configuration

## Objective

Create a shopping cart using object-oriented Python with a shared GST configuration, item management, factory methods, static utility methods, and computed properties.

## Project Structure

```text
t07-p03-shopping-cart-with-shared-tax-configuration/
│
├── src/
│   └── cart/
│       ├── __init__.py
│       └── cart.py
│
├── main.py
├── pyproject.toml
├── requirements.txt
└── README.md
```

## Implementation

### Cart Class

Implemented the `Cart` class with the following features:

- `TAX_RATE`: Class attribute shared across all cart instances, set to `0.18`.
- `items`: Instance attribute that stores individual cart items.
- `add_item(name, price, qty)`: Adds an item with its price and quantity.
- `from_items(items)`: Class method that creates a cart from an existing list of items.
- `format_money(value)`: Static method that formats monetary values to two decimal places.

### Computed Properties

- `subtotal`: Calculates the total price before tax.
- `tax`: Calculates GST using the shared tax rate.
- `total`: Calculates the final amount including GST.

### Validation

- Rejects non-positive item prices.
- Rejects non-positive quantities.
- Raises `ValueError` for invalid item details.

## Sample Execution

Input:

```text
Enter number of items: 2
Enter item name: Pen
Enter item price: 10
Enter quantity: 5
Enter item name: Notebook
Enter item price: 50
Enter quantity: 2
```

Output:

```text
Subtotal: 150.00
Tax: 27.00
Total: 177.00
```

## Factory Method Example

The `from_items()` class method can also construct a cart directly from an existing list:

```python
cart = Cart.from_items([
    ("Pen", 10, 5),
    ("Notebook", 50, 2)
])

print(cart.subtotal, cart.tax, cart.total)
```

Output:

```text
150 27.0 177.0
```

## Setup and Execution

Activate the shared Topic 7 virtual environment from the topic root:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install exercise dependencies:

```powershell
uv pip install -r .\t07-p03-shopping-cart-with-shared-tax-configuration\requirements.txt
```

Run from the exercise directory:

```powershell
$env:PYTHONPATH = "src"
python main.py
```

## Code Quality Checks

Run from the Topic 7 root:

```powershell
uv run --active python -m black --check .\t07-p03-shopping-cart-with-shared-tax-configuration
uv run --active ruff check .\t07-p03-shopping-cart-with-shared-tax-configuration
uv run --active ruff format --check .\t07-p03-shopping-cart-with-shared-tax-configuration
uv run --active mypy --strict .\t07-p03-shopping-cart-with-shared-tax-configuration\src
```

## Concepts Practiced

- Class attributes and instance attributes
- Class methods using `@classmethod`
- Static methods using `@staticmethod`
- Computed properties using `@property`
- Object initialization through factory methods
- Managing collections inside objects
- Input validation and exception handling

## Industry Skill Learned

Understanding class-level shared configuration, factory methods, static utility methods, and computed properties to build maintainable shopping cart systems.