"""
Problem: T04-P05 - Resilient Exchange-Rate Client
Author: Utakarsh Jain

Implement retry and TTL cache decorators using closures.
"""

import time
from collections.abc import Callable
from functools import wraps
from typing import ParamSpec, TypeVar

P = ParamSpec("P")
R = TypeVar("R")


def retry(
    times: int = 3,
    *,
    sleep_fn: Callable[[float], None] = time.sleep,
) -> Callable[[Callable[P, R]], Callable[P, R]]:
    """Return a decorator that retries a function after failures."""
    if times < 1:
        raise ValueError("Retry count must be at least 1.")

    def decorator(func: Callable[P, R]) -> Callable[P, R]:
        @wraps(func)
        def wrapper(*args: P.args, **kwargs: P.kwargs) -> R:
            for attempt in range(1, times + 1):
                try:
                    return func(*args, **kwargs)
                except Exception:
                    print(f"attempt {attempt} failed")

                    if attempt == times:
                        raise

                    sleep_fn(1.0)

            raise RuntimeError("Retry attempts exhausted.")

        return wrapper

    return decorator


def ttl_cache(
    seconds: float = 60,
    *,
    clock: Callable[[], float] = time.monotonic,
) -> Callable[[Callable[P, R]], Callable[P, R]]:
    """Return a decorator that caches successful results for a fixed duration."""
    if seconds <= 0:
        raise ValueError("Cache duration must be positive.")

    def decorator(func: Callable[P, R]) -> Callable[P, R]:
        cache: dict[tuple[object, ...], tuple[float, R]] = {}

        @wraps(func)
        def wrapper(*args: P.args, **kwargs: P.kwargs) -> R:
            key = (*args, *kwargs.items())
            current_time = clock()

            cached = cache.get(key)

            if cached is not None:
                cached_time, cached_result = cached

                if current_time - cached_time < seconds:
                    print("cache hit")
                    return cached_result

            # Cache only successful function results.
            result = func(*args, **kwargs)
            cache[key] = (clock(), result)

            return result

        return wrapper

    return decorator


def main() -> None:
    """Demonstrate retry and caching with an input-controlled API simulation."""
    rate = float(input("Enter successful exchange rate: "))
    remaining_failures = int(input("Enter number of initial API failures: "))

    if rate <= 0 or remaining_failures < 0:
        raise ValueError("Rate must be positive and failures cannot be negative.")

    current_time = [0.0]
    underlying_calls = 0

    def clock() -> float:
        """Return the current simulated time."""
        return current_time[0]

    def sleep_fn(seconds: float) -> None:
        """Advance simulated time instead of waiting."""
        current_time[0] += seconds

    def api_get_rate(currency: str) -> float:
        """Simulate an exchange-rate API call."""
        nonlocal remaining_failures, underlying_calls

        underlying_calls += 1

        if remaining_failures > 0:
            remaining_failures -= 1
            raise ConnectionError("Temporary exchange-rate API failure.")

        print(f"API response received for {currency}")
        return rate

    # Cache successful results; retry the underlying API call on failure.
    @ttl_cache(seconds=60, clock=clock)
    @retry(times=3, sleep_fn=sleep_fn)
    def get_rate(currency: str) -> float:
        """Get an exchange rate with retry and caching."""
        return api_get_rate(currency)

    print(f"Exchange rate: {get_rate('USD')}")

    # Simulate the second request happening 10 seconds later.
    current_time[0] += 10

    print(f"Exchange rate: {get_rate('USD')}")
    print(f"Underlying calls: {underlying_calls}")


if __name__ == "__main__":
    main()
