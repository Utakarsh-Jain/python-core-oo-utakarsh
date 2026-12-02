# 3.5 · Memory-Efficient Revenue Aggregation

**Difficulty:** Hard

## Industry Scenario
A finance job crashed with an out-of-memory error while summing a million-row order file using a list comprehension. The fix was a generator expression.

## Task
Generate 1,000,000 orders where amount = i % 2000. Compute the total of amounts above 1000 using:
1. A list comprehension.
2. A generator expression.

Measure peak memory with `tracemalloc` for both and report the difference.

## Sample Input
```python
n = 1_000_000
```

## Sample Output
```text
Total revenue (amount > 1000): 749250000
List comprehension peak memory: ~ 8 MB or more
Generator expression peak memory: < 0.1 MB
```

*Memory figures are indicative and depend on the machine.*

## Concept Used
- List comprehensions
- Generator expressions
- Lazy evaluation
- Memory profiling with `tracemalloc`
- Revenue aggregation

## Execution
```powershell
uv run --active python src/revenue_aggregation/aggregation.py
```