"""
Problem: T05-P03 - E-Commerce Toolkit Package Layout
Author: Utakarsh Jain

Provides inventory stock checking.
"""


def is_in_stock(quantity: int) -> bool:
    """Check whether the product is available in stock."""
    return quantity > 0
