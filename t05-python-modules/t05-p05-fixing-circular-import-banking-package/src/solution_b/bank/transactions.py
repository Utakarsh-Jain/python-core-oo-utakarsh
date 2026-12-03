"""
Problem: T05-P05 - Circular Import Solution B
Author: Utakarsh Jain

Provides transaction functionality.
"""
from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .accounts import Account


class Transaction:
    """Represent a bank transaction."""

    def __init__(self, account: Account, amount: float) -> None:
        self.account = account
        self.amount = amount
