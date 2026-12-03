"""
Problem: T05-P05 - Circular Import in Banking Package
Author: Utakarsh Jain

Transaction module with a circular dependency.
"""

from bank.accounts import Account


class Transaction:
    """Represent a bank transaction."""

    def __init__(self, account: Account, amount: float) -> None:
        self.account = account
        self.amount = amount
