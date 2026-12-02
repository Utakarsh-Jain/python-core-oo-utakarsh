"""
Problem: T05-P03 - E-Commerce Toolkit Package Layout
Author: Utakarsh Jain

Exposes the public E-Commerce toolkit API.
"""

from .pricing.tax import gst


def calculate_total(
    items: list[float],
    gst_rate: float = 0.18,
) -> float:
    """Calculate the total price including GST."""
    subtotal = sum(items)
    return subtotal + gst(subtotal, gst_rate)


__all__ = ["calculate_total"]
