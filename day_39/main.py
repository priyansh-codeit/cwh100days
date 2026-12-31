"""Day 39 · Quiz solution

A loop reuses the same scoring rules for every question. A wrong answer ends the round.

Try it: Add a third question and double its prize.
"""

questions = [
    ("Which type holds text?", ["int", "str", "bool"], 2),
    ("What is 2 ** 3?", ["6", "9", "8"], 3),
]
prize = 0
for level, (prompt, choices, correct) in enumerate(questions, 1):
    print(prompt)
    for number, choice in enumerate(choices, 1):
        print(number, choice)
    answer = input("Option number: ").strip()
    if answer != str(correct):
        print("Correct answer:", choices[correct - 1])
        break
    prize = 100 * 2 ** (level - 1)
    print(f"Level {level} cleared")
print(f"Prize: ₹{prize}")
