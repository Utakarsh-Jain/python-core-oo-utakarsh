"""
Problem: T05-P05 - Circular Import in Banking Package
Author: Utakarsh Jain

Bank account module with a circular dependency.
"""

from bank.transactions import Transaction


class Account:
    """Represent a bank account."""

    def __init__(self, account_id: str) -> None:
        self.account_id = account_id
        self.transactions: list[Transaction] = []
