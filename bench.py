import random
import time

from algorithms import binary_search
sizes = [1000, 10000, 100000, 1000000]
print(f"{'Size':<12} {'List':<12} {'Binary':<12} {'Set':<12}")
for n in sizes:
    numbers = list(range(n))
    lookup_values = [random.randint(0, n - 1) for _ in range(500)]
    number_set = set(numbers)
    start = time.perf_counter()

    for value in lookup_values:
        value in numbers

    list_time = time.perf_counter() - start
    start = time.perf_counter()

    for value in lookup_values:
        binary_search(numbers, value)

    binary_time = time.perf_counter() - start
    start = time.perf_counter()

    for value in lookup_values:
        value in number_set

    set_time = time.perf_counter() - start
    print(f"{n:<12} {list_time:.6f} {binary_time:.6f} {set_time:.6f}")