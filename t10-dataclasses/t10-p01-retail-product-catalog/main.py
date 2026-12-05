from dataclasses import FrozenInstanceError

from catalog import Product

items = [
    Product("P3", "Mouse", 499),
    Product("P1", "Keyboard", 1299),
    Product("P2", "Cable", 99),
]

sorted_items = sorted(items, key=lambda product: product.price)

print([product.name for product in sorted_items])

try:
    items[0].price = 1
except FrozenInstanceError as error:
    print(f"FrozenInstanceError: {error}")
