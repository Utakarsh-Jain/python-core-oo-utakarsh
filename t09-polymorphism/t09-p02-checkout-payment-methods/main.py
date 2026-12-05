# Process checkout using multiple payment methods

from payments import CardPayment, UpiPayment, WalletPayment, checkout

card_number = input("Enter card number: ")
upi_id = input("Enter UPI ID: ")
wallet_balance = float(input("Enter wallet balance: "))
amount = float(input("Enter payment amount: "))

try:
    methods = [
        CardPayment(card_number),
        UpiPayment(upi_id),
        WalletPayment(wallet_balance),
    ]

    results = checkout(methods, amount)

    for result in results:
        print(result)

except ValueError as error:
    print(f"ValueError: {error}")
