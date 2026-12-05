from orders import LineItem, Order

order = Order(
    "O1",
    [
        LineItem("P1", 2, 499.0),
        LineItem("P2", 1, 150.0),
    ],
)

print(order.total)

try:
    Order("O2", [LineItem("P2", 0, 150.0)])
except ValueError as error:
    print(f"ValueError: {error}")
