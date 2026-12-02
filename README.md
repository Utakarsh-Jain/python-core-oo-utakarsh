# Topic 3 – Python Comprehensions

**Author:** Utakarsh Jain  
**Topic:** Comprehensions  
**Difficulty Levels:** Easy, Intermediate, Hard  
**Python Version:** 3.11+

## Overview

This topic focuses on Python comprehensions for filtering, transforming, and processing collections efficiently. It covers list, dictionary, and set comprehensions, nested comprehensions, generator expressions, and memory profiling.

## Learning Objectives

- Understand and implement list comprehensions.
- Use dictionary comprehensions for filtering and transforming data.
- Apply set comprehensions to extract unique values.
- Work with nested comprehensions and 2D lists.
- Use `zip()` for column-wise data processing.
- Understand generator expressions and lazy evaluation.
- Measure memory consumption using `tracemalloc`.

## Problems

### 3.1 – In-Stock Product Listing

**Difficulty:** Easy

**Industry Scenario:** An e-commerce storefront must show only products that are in stock, with names in upper case on the banner.

**Task:** Use a list comprehension to return upper-cased names of products whose stock is greater than 0.

**Sample Input:**
```python
[
    {'name': 'Laptop', 'stock': 5},
    {'name': 'Mouse', 'stock': 12},
    {'name': 'Webcam', 'stock': 0},
]
```

**Expected Output:**
```python
['LAPTOP', 'MOUSE']
```

**Concepts:** List comprehension, filtering, and transformation.

### 3.2 – Department-wise Salary Revision

**Difficulty:** Easy

**Industry Scenario:** HR approves a 10 percent raise for the Engineering department only.

**Task:** Use a dict comprehension to produce a mapping of employee name to revised salary (rounded to whole rupees) for Engineering employees.

**Sample Input:**
```python
{
    'Asha': {'dept': 'Eng', 'salary': 80000},
    'Ravi': {'dept': 'HR', 'salary': 50000},
    'Meena': {'dept': 'Eng', 'salary': 90000},
}
```

**Expected Output:**
```python
{'Asha': 88000, 'Meena': 99000}
```

**Concepts:** Dictionary comprehension, filtering dictionary entries, and value transformation.

### 3.3 – Suspicious IP Extraction from Server Logs

**Difficulty:** Intermediate

**Industry Scenario:** A security analyst wants the unique IP addresses that produced server errors (status 500 and above), and how many errors each caused.

**Task:** Parse log lines, then use a set comprehension for unique IPs and a dict comprehension for error counts.

**Sample Input:**
```python
[
    '10.0.0.1 GET /home 200',
    '10.0.0.2 POST /pay 500',
    '10.0.0.3 GET /cart 502',
    '10.0.0.2 GET /pay 503',
]
```

**Expected Output:**
```python
ips = ['10.0.0.2', '10.0.0.3']
counts = {'10.0.0.2': 2, '10.0.0.3': 1}
```

**Concepts:** Set comprehension, dictionary comprehension, log parsing, and filtering.

### 3.4 – Cinema Seat Availability Grid

**Difficulty:** Intermediate

**Industry Scenario:** A ticketing platform stores a seat map as a 2D list where 1 means booked and 0 means free. It must list free seats and show how full each row is.

**Task:** Use nested comprehensions to flatten the grid into free seat labels (row letter plus seat number) and compute row occupancy percentages. Use `zip(*grid)` for column occupancy.

**Sample Input:**
```python
grid = [
    [1, 0, 1],
    [0, 0, 1],
    [1, 1, 0],
]
```

**Expected Output:**
```python
free = ['A2', 'B1', 'B2', 'C3']
row_occupancy = [66.7, 33.3, 66.7]
```

**Concepts:** Nested comprehensions, 2D list processing, `enumerate()`, and `zip()`.

### 3.5 – Memory-Efficient Revenue Aggregation

**Difficulty:** Hard

**Industry Scenario:** A finance job crashed with an out-of-memory error while summing a million-row order file using a list comprehension. The fix was a generator expression.

**Task:** Generate 1,000,000 orders where amount = i % 2000. Compute the total of amounts above 1000 using:
1. A list comprehension.
2. A generator expression.

Measure peak memory with `tracemalloc` for both and report the difference.

**Sample Input:**
```python
n = 1_000_000
```

**Expected Output:**
```text
Total revenue (amount > 1000): 749250000
List comprehension peak memory : ~ 8 MB or more
Generator expression peak memory: < 0.1 MB
```

*Memory figures are indicative and depend on your machine.*

**Concepts:** List comprehension, generator expression, lazy evaluation, `tracemalloc`, and memory profiling.

## Project Structure

```text
t03-python-comprehensions/
│
├── README.md
│
├── t03-p01-in-stock-product-listing/
│   ├── README.md
│   ├── pyproject.toml
│   ├── requirements-dev.txt
│   └── src/
│       └── in_stock_products/
│           ├── __init__.py
│           └── listing.py
│
├── t03-p02-department-wise-salary-revision/
│   ├── README.md
│   ├── pyproject.toml
│   ├── requirements-dev.txt
│   └── src/
│       └── salary_revision/
│           ├── __init__.py
│           └── revision.py
│
├── t03-p03-suspicious-ip-extraction/
│   ├── README.md
│   ├── pyproject.toml
│   ├── requirements-dev.txt
│   └── src/
│       └── suspicious_ips/
│           ├── __init__.py
│           └── analyzer.py
│
├── t03-p04-cinema-seat-availability-grid/
│   ├── README.md
│   ├── pyproject.toml
│   ├── requirements-dev.txt
│   └── src/
│       └── cinema_seats/
│           ├── __init__.py
│           └── availability.py
│
└── t03-p05-memory-efficient-revenue-aggregation/
    ├── README.md
    ├── pyproject.toml
    ├── requirements-dev.txt
    └── src/
        └── revenue_aggregation/
            ├── __init__.py
            └── aggregation.py
```

## Development Tools

- Python 3.11+
- uv – Python project and environment management
- Black – Code formatting
- Ruff – Linting and formatting
- Mypy – Static type checking

## Code Quality Checks

Run the following commands from an individual problem directory:

```powershell
uv run --active python -m black .
uv run --active ruff format .
uv run --active ruff check .
uv run --active mypy --strict src
```

## Key Takeaways

By completing this topic, the learner gains practical experience in writing concise Python code using comprehensions, processing structured data, extracting unique records, handling 2D collections, and improving memory efficiency with generator expressions.

---

**Author:** Utakarsh Jain
