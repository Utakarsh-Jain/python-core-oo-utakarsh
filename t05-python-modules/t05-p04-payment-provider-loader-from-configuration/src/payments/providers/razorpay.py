"""
Problem: T05-P04 - Payment Provider Loader
Author: Utakarsh Jain

Razorpay payment provider.
"""


def charge(amount: float) -> str:
    """Process payment using Razorpay."""
    return f"Charged {amount:g} via razorpay"
