# Run savings account operations using user input

from account.account import Account

owner = input("Enter account owner: ")
balance = float(input("Enter opening balance: "))

acc = Account(owner, balance)

# Deposit money
try:
    deposit_amount = float(input("Enter deposit amount: "))
    acc.deposit(deposit_amount)
    print(f"Balance after deposit: {acc.balance}")

    # Withdraw money
    withdraw_amount = float(input("Enter withdrawal amount: "))
    acc.withdraw(withdraw_amount)
    print(f"Current balance: {acc.balance}")

except ValueError as error:
    print(f"ValueError: {error}")
