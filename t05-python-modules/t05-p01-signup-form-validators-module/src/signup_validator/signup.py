"""
Problem: T05-P01 - Signup Form Validators Module
Author: Utakarsh Jain

Validate signup details using reusable imported functions...
"""

from signup_validator.validators import is_strong_password, is_valid_email


def signup(email: str, password: str) -> dict[str, bool | list[str]]:
    """Validate signup details and return the result with errors."""
    errors: list[str] = []

    if not is_valid_email(email):
        errors.append("invalid_email")

    if not is_strong_password(password):
        errors.append("weak_password")

    return {
        "ok": not errors,
        "errors": errors,
    }


def main() -> None:
    """Accept signup details and display validation results."""
    email = input("Enter email: ")
    password = input("Enter password: ")

    print(signup(email, password))


if __name__ == "__main__":
    main()
