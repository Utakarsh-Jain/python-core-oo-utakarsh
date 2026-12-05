# Event-Sourced Account with Typed Events

## Overview
An event-sourced bank account implementation using Python dataclasses. Account transactions are represented as immutable events, serialized to JSON, reconstructed using a type registry, and replayed to calculate the account balance.

## Features
- Defines `Deposited` and `Withdrawn` frozen dataclasses.
- Uses `slots=True` and `kw_only=True`.
- Serializes events using `to_dict()`.
- Reconstructs events using `from_dict()` and a type registry.
- Raises `UnknownEventError` for unsupported event types.
- Replays transaction history to calculate the account balance.
- Accepts account details and transactions through user input.

## Project Structure
```text
t10-p05-event-sourced-account/
├── src/
│   └── bank/
│       ├── __init__.py
│       └── events.py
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

## Example Interaction
```text
Enter account ID: A1
Enter number of events: 2

Event 1
Enter event type (deposit/withdraw): deposit
Enter amount: 500

Event 2
Enter event type (deposit/withdraw): withdraw
Enter amount: 200

Balance: 300
```

## Key Concepts
- `frozen=True`: prevents modification of event instances.
- `slots=True`: reduces per-instance memory overhead.
- `kw_only=True`: requires keyword arguments during event creation.
- Type registry: maps event names to their corresponding classes.
- JSON serialization and reconstruction.
- Event replay: derives the balance from transaction history.

## Technologies
- Python 3.11+
- Dataclasses
- JSON
- Black
- Ruff
- Mypy