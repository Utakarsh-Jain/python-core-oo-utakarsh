# 4.5 · Resilient Exchange-Rate Client with Retry and Cache Decorators

**Difficulty:** Hard

## Industry Scenario
A fintech app calls a flaky exchange-rate API. It must retry transient failures and cache successful answers for 60 seconds to save paid API calls.

## Task
Implement two decorators using closures and `functools.wraps`:

- `@retry(times=3)` – retries a function after failures, up to the configured number of attempts.
- `@ttl_cache(seconds=60)` – caches successful function results for the configured duration.

Inject clock and sleep functions so the behavior can be tested without real waiting.

Count actual calls to the underlying function.

## Sample Scenario
The underlying `get_rate('USD')` fails twice, then returns `83.2`.

```python
get_rate("USD")
get_rate("USD")  # 10 seconds later
```

## Sample Output
```text
attempt 1 failed
attempt 2 failed
83.2
cache hit
83.2
underlying calls = 3
```

## Concepts Learned
- Decorators and closures
- `functools.wraps`
- First-class functions
- Retry logic and TTL caching
- Dependency injection for clock and sleep
- Counting underlying API calls

## Execution
```powershell
uv run --active python src/exchange_client/client.py
```