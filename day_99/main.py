"""Day 99 · Water reminder solution

A bounded loop stops after the requested number of reminders. The interval is in seconds.

Try it: Run with --seconds 3600 --count 2 for two hourly terminal reminders.
"""

import argparse
import time
import math

parser = argparse.ArgumentParser()
parser.add_argument("--seconds", type=float, default=0.1)
parser.add_argument("--count", type=int, default=3)
args = parser.parse_args()
if not math.isfinite(args.seconds) or args.seconds <= 0 or args.count < 1:
    parser.error("Use a positive interval and count")
for i in range(1, args.count + 1):
    time.sleep(args.seconds)
    print(f"{i}/{args.count} · Time for water!", flush=True)
