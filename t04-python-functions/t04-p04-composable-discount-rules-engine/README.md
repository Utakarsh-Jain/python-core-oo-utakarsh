# 4.4 · Composable Discount Rules Engine

**Difficulty:** Intermediate

## Industry Scenario
Marketing changes discount campaigns weekly. Engineers do not want a new if branch for every campaign.

## Task
Create three rule factories:
- `percent_off(pct)` – returns a function that applies a percentage discount.
- `flat_off(amount)` – returns a function that deducts a fixed amount.
- `min_price(floor)` – returns a function that ensures the price does not fall below the specified floor.

Implement `apply_discounts(price, rules)` to apply the supplied functions in order.

## Sample Input
```python
apply_discounts(2000.0, [percent_off(10), flat_off(100), min_price(500)])

apply_discounts(550.0, [percent_off(10), flat_off(100), min_price(500)])
```

## Sample Output
```text
1700.0
500.0
```

## Concepts Learned
- First-class functions
- Closures and nested functions
- Callable type hints
- Function composition and rule pipelines

## Execution
```powershell
uv run --active python src/discount_engine/discounts.py
```