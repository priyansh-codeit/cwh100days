"""Day 84 · Clock selection

Use monotonic time for deadlines and wall time for calendar dates. A
supplied clock makes the deadline test deterministic.

Watch out: Subtracting wall clock timestamps can be misleading if the
system clock changes.

Try it: Test the exact expiry instant.
"""

import time


def remaining(deadline, clock=time.monotonic):
    return max(0, deadline - clock())


print(remaining(10, lambda: 7), remaining(10, lambda: 12))
