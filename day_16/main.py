"""Day 16 · Match and case

A match statement compares a value against patterns in order. The wildcard catches remaining cases.

Try it: Add a case for "pause".
"""

command = "start"
match command:
    case "start":
        print("Running")
    case "stop":
        print("Stopped")
    case _:
        print("Unknown command")
