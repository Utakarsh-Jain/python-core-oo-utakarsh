# 5.1 · Signup Form Validators Module

**Difficulty:** Easy

## Industry Scenario
Three web apps in a company each wrote their own email and password checks, and each has different bugs. The team creates one shared module.

## Task
Create a reusable `validators.py` module containing:

- `is_valid_email(text)` – validates email structure.
- `is_strong_password(text)` – checks for at least 8 characters, one uppercase letter, one digit, and one symbol.

In `signup.py`, import these functions and return the combined validation result.

## Sample Input
```python
signup("asha@x.com", "Passw0rd!")
signup("asha", "abc")
```

## Sample Output
```python
{"ok": True, "errors": []}
{"ok": False, "errors": ["invalid_email", "weak_password"]}
```

## Concepts Learned
- Creating reusable Python modules
- Importing functions from another module
- Code reuse across applications
- Input validation

## Execution
From the problem directory:

```powershell
$env:PYTHONPATH = "src"
uv run --active python -m signup_validator.signup
```