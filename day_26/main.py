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


for hour in (0, 11, 12, 17, 18, 23):
    print(hour, greeting(hour))
print("Now:", greeting(datetime.now().hour))
