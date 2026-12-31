"""Day 08 · Calculator solution

Division gives a quotient, while % returns the remainder.

Try it: Set b to zero and check which operations still work.
"""

a, b = 19, 4
print("Sum:", a + b)
print("Difference:", a - b)
print("Product:", a * b)
if b == 0:
    print("Cannot divide by zero")
else:
    print("Quotient:", a / b)
    print("Remainder:", a % b)
