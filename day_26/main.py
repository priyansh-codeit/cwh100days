"""Day 26 · Greeting solution

Using a function makes time boundaries easy to test without waiting for the clock.

Try it: Check midnight, noon and the start of evening.
"""

from datetime import datetime


def greeting(hour):
    if hour < 12:
        return "Good morning"
    if hour < 18:
        return "Good afternoon"
    return "Good evening"


if __name__ == "__main__":
    name = input("Your name: ").strip() or "friend"
    while True:
        value = input("Local time in HH:MM (Enter for now): ").strip()
        try:
            clock = datetime.strptime(value, "%H:%M") if value else datetime.now()
            break
        except ValueError:
            print("Use a 24-hour time like 18:30")
    print(f"{greeting(clock.hour)}, {name}!")
