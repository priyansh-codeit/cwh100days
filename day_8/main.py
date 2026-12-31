"""Day 08 · Calculator solution

Division gives a quotient, while % returns the remainder.

Try it: Enter 19 / 0 and check which operations still work.
"""


def calculate(a, op, b):
    if op == "+":
        return a + b
    if op == "-":
        return a - b
    if op == "*":
        return a * b
    if op == "/":
        return a / b
    if op == "%":
        return a % b
    raise ValueError("Choose +, -, *, / or %")


if __name__ == "__main__":
    while True:
        expression = input("Calculation (e.g. 19 % 4), or q: ").strip()
        if expression.lower() == "q":
            break
        parts = expression.split()
        if len(parts) != 3:
            print("Separate two numbers and an operator with spaces")
            continue
        left, op, right = parts
        try:
            print("Result:", calculate(float(left), op, float(right)))
        except ZeroDivisionError:
            print("Cannot divide by zero")
        except ValueError as error:
            print(error)
