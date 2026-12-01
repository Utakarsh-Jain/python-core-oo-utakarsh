# Topic 2 – Python Collections

**Author:** Utakarsh Jain  
**Python Version:** 3.11+

## Overview

This topic covers Python's built-in collection data structures and their practical applications through industry-oriented problems.

The exercises focus on lists, tuples, dictionaries, sets, and deques, along with collection operations, data processing, and algorithmic thinking.

## Problems

| No. | Problem | Difficulty | Main Concepts |
|---|---|---|---|
| P01 | Hospital OPD Queue Manager | Intermediate | Lists, append, insert, pop, remove |
| P02 | Delivery Route Waypoints | Beginner | Tuples, unpacking, min, max |
| P03 | Multi-Warehouse Stock Consolidation | Intermediate | Dictionaries, dict.get(), merging |
| P04 | Social Network Follow Suggestions | Intermediate | Sets, dictionaries, sorting |
| P05 | Card Fraud Velocity Detector | Hard | Deque, sliding windows, sets |

---

## P01 – Hospital OPD Queue Manager

**Industry Scenario:** A hospital manages its outpatient department queue, giving emergency patients priority over regular patients.

**Problem:** Process queue operations such as registering patients, adding emergency patients, cancelling registrations, and serving the next patient.

**Concepts Learned:**
- Python lists
- `append()`, `insert()`, `pop()`, and `remove()`
- Queue management
- Conditional operations

**Execution:**

```powershell
uv run --active python t02-p01-hospital-opd-queue-manager/src/hospital_queue/queue_manager.py
```

## P02 – Delivery Route Waypoints

**Industry Scenario:** A delivery application processes geographical coordinates to understand the start, end, and boundaries of a delivery route.

**Problem:** Process a list of coordinate tuples, identify the starting and ending waypoints, and calculate the geographical bounding box.

**Concepts Learned:**
- Tuples and immutability
- Tuple unpacking
- List comprehensions
- `min()` and `max()`

**Execution:**

```powershell
uv run --active python t02-p02-delivery-route-waypoints/src/delivery_waypoints/waypoints.py
```

## P03 – Multi-Warehouse Stock Consolidation

**Industry Scenario:** A retailer consolidates stock quantities from multiple warehouses to identify products requiring replenishment.

**Problem:** Merge two warehouse inventory dictionaries by adding quantities for matching SKUs and identify low-stock products based on a reorder level.

**Concepts Learned:**
- Dictionary operations
- Dictionary merging
- `dict.get()`
- Sorting dictionary keys
- Inventory consolidation

**Execution:**

```powershell
uv run --active python t02-p03-multi-warehouse-stock-consolidation/src/stock_consolidation/inventory.py
```

## P04 – Social Network Follow Suggestions

**Industry Scenario:** A social networking application recommends accounts based on the follow relationships of people a user already follows.

**Problem:** Use a dictionary of sets to suggest accounts, rank them by the number of followees following them, and exclude the current user and already-followed accounts.

**Concepts Learned:**
- Dictionaries containing sets
- Set membership
- Nested iteration
- Dictionary counting using `get()`
- Custom sorting

**Execution:**

```powershell
uv run --active python t02-p04-social-network-follow-suggestions/src/follow_suggestions/suggestions.py
```

## P05 – Card Fraud Velocity Detector

**Industry Scenario:** A payment company detects suspicious card activity using transaction frequency and device usage patterns.

**Problem:** Process transactions in timestamp order and generate alerts when:
- A card makes more than 3 transactions within 60 seconds.
- A card uses 3 or more distinct devices within 10 minutes.

Only the first transaction triggering each rule per card is reported.

**Concepts Learned:**
- `collections.deque`
- Dictionary of deques
- Sliding-window algorithms
- Set operations
- Timestamp-based processing

**Execution:**

```powershell
uv run --active python t02-p05-card-fraud-velocity-detector/src/fraud_detector/detector.py
```

---

## Development Setup

The topic uses one shared virtual environment for all five problems.

**Create environment:**

```powershell
uv venv --python 3.11
```

**Activate environment:**

```powershell
.\.venv\Scripts\Activate.ps1
```

**Install development tools:**

```powershell
uv pip install ruff mypy
```

## Code Quality Checks

Run the following commands from the Topic 2 root directory:

```powershell
uv run --active ruff format .
uv run --active ruff check .
uv run --active ruff format --check .
uv run --active mypy --strict .
```

## Technologies Used

- Python 3.11+
- uv – Python package and environment management
- Ruff – Formatting and linting
- Mypy – Static type checking
- Git and GitHub – Version control

## Learning Outcomes

After completing this topic, the following concepts have been practised:

1. Managing queues using Python lists.
2. Understanding tuple immutability and unpacking.
3. Merging dictionaries and consolidating inventory.
4. Applying set operations to recommendation systems.
5. Implementing sliding-window algorithms using deques.
6. Using Python collections to solve practical industry problems.

---

**Author:** Utakarsh Jain  
**Repository:** Python Core & OO Python
