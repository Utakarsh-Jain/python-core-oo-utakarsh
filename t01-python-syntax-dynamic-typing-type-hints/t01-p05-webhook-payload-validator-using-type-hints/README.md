# P05 - Webhook Payload Validator Using Type Hints

## Problem Statement

Validate payment webhook payloads using Python TypedDict and type hints.

## Requirements

- Define PaymentEvent using TypedDict.
- Support event_id, amount and currency fields.
- Support optional metadata.
- Use Literal for accepted currencies.
- Use get_type_hints, get_origin and get_args.
- Return all validation errors as a list of strings.

## Run

From the Topic 1 directory:

```powershell
uv run --active python t01-p05-webhook-payload-validator-using-type-hints/src/payment_validator/validator.py