# Shopping cart with shared tax configuration and computed properties


class Cart:
    TAX_RATE = 0.18

    def __init__(self) -> None:
        self.items: list[tuple[str, float, int]] = []

    # Add an item with its price and quantity
    def add_item(self, name: str, price: float, qty: int) -> None:
        if price <= 0 or qty <= 0:
            raise ValueError("Price and quantity must be positive")

        self.items.append((name, price, qty))

    # Create a cart from an existing list of items
    @classmethod
    def from_items(cls, items: list[tuple[str, float, int]]) -> "Cart":
        cart = cls()

        for name, price, qty in items:
            cart.add_item(name, price, qty)

        return cart

    # Format a monetary value
    @staticmethod
    def format_money(value: float) -> str:
        return f"{value:.2f}"

    # Calculate subtotal before tax
    @property
    def subtotal(self) -> float:
        return sum(price * qty for _, price, qty in self.items)

    # Calculate tax amount
    @property
    def tax(self) -> float:
        return self.subtotal * self.TAX_RATE

    # Calculate final amount including tax
    @property
    def total(self) -> float:
        return self.subtotal + self.tax
