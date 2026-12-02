"""
Problem: T05-P01 - Signup Form Validators Module
Author: Utakarsh Jain

Provide reusable email and password validation functions.
"""

import re


def is_valid_email(text: str) -> bool:
    """Check whether the email has a valid basic structure."""
    pattern = r"[^@\s]+@[^@\s]+\.[^@\s]+"
    return re.fullmatch(pattern, text) is not None


def is_strong_password(text: str) -> bool:
    """Check password length, uppercase, digit, and symbol requirements."""
    has_minimum_length = len(text) >= 8
    has_uppercase = any(char.isupper() for char in text)
    has_digit = any(char.isdigit() for char in text)
    has_symbol = any(not char.isalnum() and not char.isspace() for char in text)

    return has_minimum_length and has_uppercase and has_digit and has_symbol
