"""
Problem: T05-P03 - E-Commerce Toolkit Package Layout
Author: Utakarsh Jain

Provides GST calculation.
"""


def gst(amount: float, gst_rate: float = 0.18) -> float:
    """Calculate GST for the given amount."""
    return amount * gst_rate
