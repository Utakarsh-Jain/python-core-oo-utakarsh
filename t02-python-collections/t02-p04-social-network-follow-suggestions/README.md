# Social Network Follow Suggestions

## Problem Statement
Suggest accounts that a user does not follow yet, based on the accounts followed by their existing followees.

## Industry Scenario
A social networking application recommends new accounts by analysing the follow relationships of people a user already follows.

## Requirements
- Use a dictionary of sets to represent follow relationships.
- Count how many followees follow each suggested account.
- Exclude the current user.
- Exclude accounts the user already follows.
- Rank suggestions by recommendation count in descending order.
- Use account name as the tie-breaker.

## Sample Input

```python
follows = {
    "asha": {"ravi", "meena", "kiran"},
    "ravi": {"meena", "john"},
    "meena": {"john", "kiran", "priya"},
    "kiran": {"asha"},
}
user = "asha"
```

## Sample Output

```text
Follow suggestions: [('john', 2), ('priya', 1)]
```

## Concepts Used
- Dictionary of sets
- Set membership
- Nested iteration
- Dictionary counting using `get()`
- Sorting with custom keys

## Industry Skill
Set operations and graph-like thinking used in recommendation systems.

## Technologies
- Python 3.11+
- Ruff
- Mypy

## Execution

```powershell
uv run --active python t02-p04-social-network-follow-suggestions/src/follow_suggestions/suggestions.py
```
