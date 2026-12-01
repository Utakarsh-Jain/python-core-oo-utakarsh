# Hospital OPD Queue Manager

## Problem Statement

Build a hospital outpatient department (OPD) queue manager using Python lists. Patients are registered in arrival order, emergency patients are given priority, and cancellations are supported.

## Industry Scenario

A hospital outpatient desk registers patients in arrival order, but emergency cases must be served first. Patients may also cancel their registration.

## Requirements

Implement a function that processes a list of operations:

- `register`: Add a patient to the end of the queue.
- `emergency`: Insert a patient at the front of the queue.
- `cancel`: Remove a patient from the waiting queue.
- `next`: Serve the first patient in the queue.

The function should return:
- `served`: List of patients who were served.
- `waiting`: List of patients still waiting.

## Sample Input

```python
[
    ("register", "Ravi"),
    ("register", "Meena"),
    ("emergency", "Kiran"),
    ("next",),
    ("cancel", "Meena"),
    ("next",),
]
```

## Sample Output

```text
served = ['Kiran', 'Ravi']
waiting = []
```

## Concepts Used

- Python Lists
- `append()`
- `insert()`
- `remove()`
- `pop()`
- Queue operations
- Time complexity

## Industry Skill Learned

Understanding queue behavior using Python lists and recognizing that `list.pop(0)` takes O(n) time because remaining elements shift after removal. This is why `collections.deque` is preferred for efficient queue operations.

## Technologies

- Python 3.11+
- uv
- Ruff
- Mypy

## Execution

Run the program from the Topic 2 directory:

```bash
uv run --active python t02-p01-hospital-opd-queue-manager/src/hospital_queue/queue_manager.py
```