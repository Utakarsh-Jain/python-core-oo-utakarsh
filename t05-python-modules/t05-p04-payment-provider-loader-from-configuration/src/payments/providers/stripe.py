"""
Problem: T05-P04 - Payment Provider Loader
Author: Utakarsh Jain

Stripe payment provider.
"""


def charge(amount: float) -> str:
    """Process payment using Stripe."""
    return f"Charged {amount:g} via stripe"
