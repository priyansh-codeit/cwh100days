"""Day 15 · Exercise 2 · Greetings

The local hour ranges from 0 to 23. A comparison can select a greeting.

Try it: Split the second branch into afternoon and evening at 18.
"""

from datetime import datetime

hour = datetime.now().hour
if hour < 12:
    print("Good morning")
else:
    print("Good day")
