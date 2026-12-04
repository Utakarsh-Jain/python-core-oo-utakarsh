# Run shopping cart operations using user input

from cart.cart import Cart

cart = Cart()

item_count = int(input("Enter number of items: "))

# Collect item details
for _ in range(item_count):
    name = input("Enter item name: ")
    price = float(input("Enter item price: "))
    qty = int(input("Enter quantity: "))

    try:
        cart.add_item(name, price, qty)
    except ValueError as error:
        print(f"ValueError: {error}")

# Display calculated cart amounts
print("Subtotal:", Cart.format_money(cart.subtotal))
print("Tax:", Cart.format_money(cart.tax))
print("Total:", Cart.format_money(cart.total))
