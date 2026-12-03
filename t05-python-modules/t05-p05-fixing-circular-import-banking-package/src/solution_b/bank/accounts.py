"""
Problem: T05-P05 - Circular Import Solution B
Author: Utakarsh Jain

Provides bank account functionality.
"""

from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .transactions import Transaction


class Account:
    """Represent a bank account."""

    def __init__(self, account_id: str) -> None:
        self.account_id = account_id
        self.transactions: list[Transaction] = []
