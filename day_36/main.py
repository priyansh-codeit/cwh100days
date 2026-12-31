"""Day 36 · Handling exceptions

Catch specific exceptions so invalid text and division by zero get different messages.

Try it: Add "2.5" to the examples and explain what int does.
"""

for raw in ("4", "0", "oops"):
    try:
        print(20 / int(raw))
    except ValueError:
        print("Need an integer")
    except ZeroDivisionError:
        print("Cannot divide by zero")
