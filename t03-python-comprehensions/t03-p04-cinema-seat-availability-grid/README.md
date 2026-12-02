# 3.4 · Cinema Seat Availability Grid

**Difficulty:** Intermediate

## Industry Scenario
A ticketing platform stores a seat map as a 2D list where 1 means booked and 0 means free. It must list free seats and show how full each row is.

## Task
Use nested comprehensions to flatten the grid into free seat labels (row letter plus seat number) and compute row occupancy percentages. Use `zip(*grid)` for column occupancy.

## Sample Input
```python
grid = [
    [1, 0, 1],
    [0, 0, 1],
    [1, 1, 0],
]
```

## Sample Output
```python
free = ["A2", "B1", "B2", "C3"]
row_occupancy = [66.7, 33.3, 66.7]
```

## Concept Used
- Nested list comprehensions
- Enumerating rows and seats
- Row-wise occupancy calculation
- `zip(*grid)` for column-wise data

## Execution
```powershell
uv run --active python src/cinema_seats/availability.py
```