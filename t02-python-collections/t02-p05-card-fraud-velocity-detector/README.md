# Card Fraud Velocity Detector

## Problem Statement
Detect suspicious card transactions using sliding time windows.

## Industry Scenario
A payments company monitors card transactions and flags cards that exceed transaction velocity limits or use multiple devices within a short period.

## Fraud Detection Rules
- **VELOCITY:** More than 3 transactions within 60 seconds.
- **DEVICE_HOPPING:** 3 or more distinct devices within 10 minutes.
- Emit only the first alert for each rule per card.

## Sample Input

```python
transactions = [
    ("T1", "C1", "D1", 0),
    ("T2", "C1", "D1", 10),
    ("T3", "C1", "D1", 20),
    ("T4", "C1", "D1", 30),
    ("T5", "C2", "D1", 35),
    ("T6", "C2", "D2", 100),
    ("T7", "C2", "D3", 200),
]
```

## Sample Output

```text
Fraud alerts: [('T4', 'VELOCITY'), ('T7', 'DEVICE_HOPPING')]
```

## Concepts Used
- Dictionary of deques
- Sliding-window algorithms
- Set operations
- Transaction sorting
- Time-based filtering

## Industry Skill
Sliding-window rules used in payment fraud detection and rate-limiting systems.

## Technologies
- Python 3.11+
- Ruff
- Mypy

## Execution

```powershell
uv run --active python t02-p05-card-fraud-velocity-detector/src/fraud_detector/detector.py
```
