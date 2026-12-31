"""Day 98 · Parallel reduction

Each process handles a separate range and returns a partial sum. The
parent combines the results and checks them against a serial
calculation.

Watch out: Overlapping chunk boundaries count some values twice. Keep
workers at module scope for spawn.

Try it: Use an odd length and verify the last value is included.
"""

from concurrent.futures import ProcessPoolExecutor


def subtotal(bounds):
    low, high = bounds
    return sum(n * n for n in range(low, high))


if __name__ == "__main__":
    end = 10001
    middle = end // 2
    with ProcessPoolExecutor(max_workers=2) as pool:
        result = sum(pool.map(subtotal, [(0, middle), (middle, end)]))
    assert result == subtotal((0, end))
    print(result)
