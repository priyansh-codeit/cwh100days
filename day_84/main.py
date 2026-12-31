"""Day 84 · The time module

Use perf_counter for elapsed time and localtime for the wall clock.

Try it: Double the delay and compare elapsed times.
"""

import time

start = time.perf_counter()
time.sleep(0.05)
print(f"Elapsed: {time.perf_counter()-start:.3f} seconds")
print(time.strftime("%H:%M:%S", time.localtime()))
