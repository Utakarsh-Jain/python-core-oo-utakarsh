# Demonstrate money operations using user input

from decimal import Decimal

from money import CurrencyMismatchError, Money

try:
    currency = input("Enter currency: ").upper()
    amount_a = Decimal(input("Enter first amount: "))
    amount_b = Decimal(input("Enter second amount: "))
    multiplier = int(input("Enter multiplication factor: "))

    a = Money(amount_a, currency)
    b = Money(amount_b, currency)

    print("Addition:", a + b)
    print("Subtraction:", a - b)
    print("Multiplication:", a * multiplier)
    print("Equality:", a == b)
    print("Less than:", a < b)
    print("Sorted:", sorted([a, b]))

    # Demonstrate set and dictionary usage
    print("Set:", {a, b})
    print("Dictionary:", {a: "First amount", b: "Second amount"})

    other_currency = input("Enter another currency: ").upper()
    c = Money(Decimal(1), other_currency)

    print("Currency test:", c + a)

except (CurrencyMismatchError, ValueError, TypeError) as error:
    print(f"{type(error).__name__}: {error}")
