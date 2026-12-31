"""Day 99 · Water reminder solution

A bounded loop stops after the requested number of reminders. The interval is in seconds.

Try it: Run with --seconds 3600 --count 2 for two hourly terminal reminders.
"""

import argparse
import time
import math


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--seconds", type=float, default=0.1)
    parser.add_argument("--count", type=int, default=3)
    parser.add_argument("--interactive", action="store_true")
    args = parser.parse_args()
    if args.interactive:
        try:
            args.seconds = float(input("Seconds between reminders: "))
            args.count = int(input("Number of reminders: "))
        except ValueError:
            parser.error("Enter seconds and a whole number of reminders")
    if (
        not math.isfinite(args.seconds)
        or not 0 < args.seconds <= 86400
        or args.count < 1
    ):
        parser.error("Choose up to 86400 seconds and a positive count")
    for i in range(1, args.count + 1):
        try:
            time.sleep(args.seconds)
        except KeyboardInterrupt:
            print("Reminders stopped")
            break
        print(f"{i}/{args.count} · Time for water!", flush=True)


if __name__ == "__main__":
    main()
