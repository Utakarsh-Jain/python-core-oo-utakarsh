# 3.2 · Department-wise Salary Revision

**Difficulty:** Easy

## Industry Scenario
HR approves a 10 percent raise for the Engineering department only.

## Task
Use a dict comprehension to produce a mapping of employee name to revised salary (rounded to whole rupees) for Engineering employees.

## Sample Input
```python
{
    "Asha": {"dept": "Eng", "salary": 80000},
    "Ravi": {"dept": "HR", "salary": 50000},
    "Meena": {"dept": "Eng", "salary": 90000},
}
```

## Sample Output
```python
{"Asha": 88000, "Meena": 99000}
```

## Concept Used
- Dictionary comprehension
- Filtering dictionary entries
- Transforming values
- Type hints with TypedDict

## Execution
```powershell
uv run --active python src/salary_revision/revision.py
```