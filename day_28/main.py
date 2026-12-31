"""Day 28 · F-strings

Expressions inside braces are evaluated. The format specifier controls decimal places.

Try it: Display the total with three decimal places.
"""

price = 12.5
quantity = 3
print(f"{quantity} notebooks cost ₹{price*quantity:.2f}")
