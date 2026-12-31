"""Day 97 · Isolate worker errors

Each future owns one result or exception. Reading results individually
allows other jobs to finish.

Watch out: Submitting tasks without collecting results can hide worker
exceptions.

Try it: Add a second invalid value and count successful jobs.
"""

from concurrent.futures import ThreadPoolExecutor

with ThreadPoolExecutor(max_workers=2) as pool:
    jobs = [pool.submit(int, value) for value in ["4", "bad", "9"]]
    for job in jobs:
        try:
            print(job.result())
        except ValueError:
            print("Invalid number")
