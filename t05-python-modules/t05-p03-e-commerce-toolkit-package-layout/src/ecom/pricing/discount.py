"""
Problem: T05-P03 - E-Commerce Toolkit Package Layout
Author: Utakarsh Jain

Provides discount calculation.
"""


def apply_discount(amount: float, discount_rate: float) -> float:
    """Calculate amount after applying discount."""
    return amount - (amount * discount_rate)
