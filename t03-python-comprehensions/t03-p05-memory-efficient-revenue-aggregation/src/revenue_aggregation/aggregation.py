"""
Problem: T03-P05 - Memory-Efficient Revenue Aggregation
Author: Utakarsh Jain

Compare list comprehension and generator expression memory usage.
"""

import tracemalloc


def measure_list_comprehension(n: int) -> tuple[int, int]:
    """Calculate revenue using a list comprehension and measure peak memory."""
    tracemalloc.start()

    # Store all qualifying order amounts in a list.
    amounts = [i % 2000 for i in range(n) if i % 2000 > 1000]

    total = sum(amounts)
    _, peak_memory = tracemalloc.get_traced_memory()
    tracemalloc.stop()

    return total, peak_memory


def measure_generator_expression(n: int) -> tuple[int, int]:
    """Calculate revenue using a generator expression and measure peak memory."""
    tracemalloc.start()

    # Generate qualifying order amounts one at a time.
    amounts = (i % 2000 for i in range(n) if i % 2000 > 1000)

    total = sum(amounts)
    _, peak_memory = tracemalloc.get_traced_memory()
    tracemalloc.stop()

    return total, peak_memory


def main() -> None:
    """Accept order count and compare memory consumption."""
    n = int(input("Enter number of orders: "))

    list_total, list_peak = measure_list_comprehension(n)
    generator_total, generator_peak = measure_generator_expression(n)

    # Convert measured memory from bytes to megabytes.
    list_memory_mb = list_peak / (1024 * 1024)
    generator_memory_mb = generator_peak / (1024 * 1024)
    memory_difference = list_memory_mb - generator_memory_mb

    print("Total revenue (amount > 1000):", list_total)
    print(f"List comprehension peak memory: {list_memory_mb:.2f} MB")
    print(f"Generator expression peak memory: {generator_memory_mb:.4f} MB")
    print(f"Memory difference: {memory_difference:.2f} MB")

    if list_total != generator_total:
        print("Warning: Revenue totals do not match.")


if __name__ == "__main__":
    main()
