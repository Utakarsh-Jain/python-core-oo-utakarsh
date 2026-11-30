"""Validate payment webhook payloads using Python type hints."""

import json
from typing import (
    Any,
    Literal,
    NotRequired,
    TypedDict,
    get_args,
    get_origin,
    get_type_hints,
)


class PaymentEvent(TypedDict):
    """Define the expected structure of a payment webhook."""

    event_id: str
    amount: int
    currency: Literal["INR", "USD"]
    metadata: NotRequired[dict[str, str]]


def _matches_type(value: object, expected_type: object) -> bool:
    """Check whether a value matches its expected type."""

    # Literal allows only the explicitly listed values.
    if get_origin(expected_type) is Literal:
        return value in get_args(expected_type)

    # Validate dictionaries and their individual key-value types.
    if get_origin(expected_type) is dict:
        if not isinstance(value, dict):
            return False

        key_type, value_type = get_args(expected_type)

        return all(
            _matches_type(key, key_type) and _matches_type(item, value_type)
            for key, item in value.items()
        )

    # Check ordinary Python types such as str and int.
    if isinstance(expected_type, type):
        return isinstance(value, expected_type)

    return False


def validate(payload: dict[str, Any], schema: type[Any]) -> list[str]:
    """Return all validation errors found in a webhook payload."""

    errors = []

    # Read field types directly from the TypedDict definition.
    field_types = get_type_hints(schema)

    # TypedDict provides separate required and optional field collections.
    required_fields = schema.__required_keys__

    for field, expected_type in field_types.items():
        # Report missing required fields but allow optional fields to be absent.
        if field not in payload:
            if field in required_fields:
                errors.append(f"{field}: missing required field")
            continue

        actual_value = payload[field]

        # Give Literal fields a specific error message.
        if get_origin(expected_type) is Literal:
            allowed_values = get_args(expected_type)

            if actual_value not in allowed_values:
                allowed_text = ", ".join(str(item) for item in allowed_values)
                errors.append(
                    f"{field}: expected one of {allowed_text}, got {actual_value}"
                )

        # Validate all other field types, including nested dictionaries.
        elif not _matches_type(actual_value, expected_type):
            actual_type = type(actual_value).__name__
            expected_name = getattr(expected_type, "__name__", str(expected_type))

            errors.append(f"{field}: expected {expected_name}, got {actual_type}")

    return errors


if __name__ == "__main__":
    # Accept a JSON webhook payload from the user.
    try:
        user_input = input("Enter payment webhook JSON: ")
        payment_payload = json.loads(user_input)

        if not isinstance(payment_payload, dict):
            raise TypeError("Webhook payload must be a JSON object.")

        # Validate the payload against the PaymentEvent schema.
        validation_errors = validate(payment_payload, PaymentEvent)

        if validation_errors:
            print("Validation errors:")
            for error in validation_errors:
                print(error)
        else:
            print("Payment webhook is valid.")

    except (json.JSONDecodeError, ValueError, TypeError) as error:
        print("Error:", error)
