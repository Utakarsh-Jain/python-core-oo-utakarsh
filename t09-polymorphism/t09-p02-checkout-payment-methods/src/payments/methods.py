# Payment methods using duck typing


class CardPayment:
    FEE_RATE = 0.02

    def __init__(self, card_number: str) -> None:
        self.card_number = card_number

    def pay(self, amount: float) -> str:
        fee = amount * self.FEE_RATE
        masked_card = f"****{self.card_number[-4:]}"

        return f"Card {masked_card} charged {amount:.2f} (fee {fee:.2f})"


class UpiPayment:
    def __init__(self, upi_id: str) -> None:
        self.upi_id = upi_id

    def pay(self, amount: float) -> str:
        return f"UPI {self.upi_id} paid {amount:.2f} (fee 0.00)"


class WalletPayment:
    def __init__(self, balance: float) -> None:
        self.balance = balance

    def pay(self, amount: float) -> str:
        if amount <= 0:
            raise ValueError("Payment amount must be positive")

        if amount > self.balance:
            raise ValueError("Insufficient wallet balance")

        self.balance -= amount

        return f"Wallet debited {amount:.2f} (balance left {self.balance:.2f})"
