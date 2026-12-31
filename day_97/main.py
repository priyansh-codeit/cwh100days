"""Day 97 · Multithreading

A thread pool can overlap waiting tasks. map collects results in the original order.

Try it: Compare one worker with three using the timer from Day 84.
"""

from concurrent.futures import ThreadPoolExecutor
import time


def read_sample(number):
    time.sleep(0.02)
    return f"Sample {number}"


with ThreadPoolExecutor(max_workers=3) as pool:
    print(list(pool.map(read_sample, range(1, 4))))
