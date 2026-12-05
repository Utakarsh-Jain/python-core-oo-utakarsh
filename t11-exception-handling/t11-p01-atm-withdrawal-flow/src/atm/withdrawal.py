def atm_withdraw(balance: int, user_input: str) -> None:
    try:
        amount = int(user_input)
    except ValueError:
        print("Please enter a valid number")
    else:
        if amount > balance:
            print(f"Insufficient funds. Balance: {balance}")
        else:
            balance -= amount
            print(f"Dispensed {amount}. Balance: {balance}")
