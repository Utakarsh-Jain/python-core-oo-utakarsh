# T11-P03 – Consistent API Error Responses

## Overview
Implements a consistent API error response contract using custom exception classes. Prevents internal exception details, such as database errors and sensitive information, from leaking into client responses.

## Features
- Defines a base `AppError` exception.
- Implements `UserNotFound` with HTTP status 404.
- Implements `ServiceUnavailable` with HTTP status 503.
- Uses `to_response()` to generate a consistent error response structure.
- Uses exception chaining with `raise ... from ...`.
- Logs the original exception cause without exposing it in the response body.
- Returns a generic HTTP 500 response for unknown exceptions.

## Project Structure
```text
t11-p03-consistent-api-error-responses/
├── src/
│   └── api_errors/
│       ├── __init__.py
│       ├── exceptions.py
│       └── handler.py
├── main.py
├── pyproject.toml
├── requirements.txt
└── README.md
```

## Run
```powershell
$env:PYTHONPATH = "src"
python main.py
```

## Sample Output
```text
(404, {'error': {'code': 'USER_NOT_FOUND', 'message': 'User 42 not found'}})
(503, {'error': {'code': 'SERVICE_UNAVAILABLE', 'message': 'orders is unavailable'}})
(500, {'error': {'code': 'INTERNAL', 'message': 'Internal server error'}})
```

## Concepts Covered
- Custom exception hierarchies
- Exception inheritance
- Exception chaining using `raise from`
- Logging exception causes
- Consistent API error contracts
- Preventing sensitive information leakage
- Generic exception handling