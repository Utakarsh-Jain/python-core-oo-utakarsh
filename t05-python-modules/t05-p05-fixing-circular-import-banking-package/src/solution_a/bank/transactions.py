"""
Problem: T05-P05 - Circular Import Solution A
Author: Utakarsh Jain

Provides transaction functionality.
"""

from .types import Account


class Transaction:
    """Represent a bank transaction."""

    def __init__(self, account: Account, amount: float) -> None:
        self.account = account
        self.amount = amount
