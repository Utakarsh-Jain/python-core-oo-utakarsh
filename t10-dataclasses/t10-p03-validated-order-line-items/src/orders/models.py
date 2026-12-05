from dataclasses import dataclass


@dataclass
class LineItem:
    sku: str
    qty: int
    unit_price: float

    def __post_init__(self) -> None:
        if self.qty <= 0:
            raise ValueError(f"qty must be positive for sku {self.sku}")

        if self.unit_price < 0:
            raise ValueError("unit_price cannot be negative")


@dataclass
class Order:
    order_id: str
    items: list[LineItem]

    @property
    def total(self) -> float:
        return sum(item.qty * item.unit_price for item in self.items)
