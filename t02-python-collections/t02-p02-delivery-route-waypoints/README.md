# Delivery Route Waypoints with Tuples

## Problem Statement

Process delivery route coordinates using Python tuples. Identify the starting and ending waypoints, calculate the geographical bounding box, and demonstrate tuple immutability.

## Industry Scenario

A food-delivery application stores each delivery stop as a latitude and longitude pair. These coordinate values should not be accidentally modified by other parts of the application.

## Requirements

- Accept a list of coordinate tuples.
- Unpack the starting and ending coordinates.
- Calculate the minimum and maximum latitude.
- Calculate the minimum and maximum longitude.
- Return the bounding box in the following order:
  `(min_lat, max_lat, min_lon, max_lon)`.
- Demonstrate that modifying a tuple raises `TypeError`.

## Sample Input

```python
[(13.08, 80.27), (13.00, 80.20), (12.97, 80.22)]
```

## Sample Output

```text
Start: (13.08, 80.27)
End: (12.97, 80.22)
Bounding box: (12.97, 13.08, 80.2, 80.27)
Tuple modification: TypeError raised (tuples are immutable).
```

## Concepts Used

- Python Tuples
- Tuple unpacking
- Immutability
- `min()` and `max()`
- List comprehensions
- Exception handling

## Industry Skill Learned

Understanding tuple immutability for protecting domain values such as geographical coordinates, and using tuple unpacking to process structured data.

## Technologies

- Python 3.11+
- uv
- Ruff
- Mypy

## Execution

Run from the Topic 2 directory:

```bash
uv run --active python t02-p02-delivery-route-waypoints/src/delivery_waypoints/waypoints.py
```
