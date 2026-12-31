"""Day 98 · Multiprocessing

Processes have separate interpreters. A main guard prevents child processes from starting new pools on import.

Try it: Compare the results with an ordinary loop before timing larger inputs.
"""

from concurrent.futures import ProcessPoolExecutor


def sum_squares(limit):
    return sum(i * i for i in range(limit))


if __name__ == "__main__":
    with ProcessPoolExecutor(max_workers=2) as pool:
        print(list(pool.map(sum_squares, [1000, 2000, 3000])))
