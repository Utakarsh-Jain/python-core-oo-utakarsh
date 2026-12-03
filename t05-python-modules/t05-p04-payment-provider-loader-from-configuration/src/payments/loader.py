"""
Problem: T05-P04 - Payment Provider Loader
Author: Utakarsh Jain

Loads payment providers dynamically.
"""

from importlib import import_module
from types import ModuleType

AVAILABLE_PROVIDERS = ("razorpay", "stripe")


class ProviderNotFoundError(Exception):
    """Raised when a payment provider is unavailable."""


def get_provider(name: str) -> ModuleType:
    """Dynamically load the requested payment provider."""
    if name not in AVAILABLE_PROVIDERS:
        available = ", ".join(AVAILABLE_PROVIDERS)
        raise ProviderNotFoundError(f"'{name}' not found. Available: {available}")

    return import_module(f"payments.providers.{name}")
