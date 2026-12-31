"""Day 21 · Function arguments

Default arguments supply missing values. Keyword arguments identify parameters by name.

Try it: Call greet with both arguments in reverse order using keywords.
"""


def greet(name, message="Hello"):
    print(f"{message}, {name}!")


greet("Priyansh")
greet("Priyansh", message="Welcome")
