"""Day 27 · Exercise 3 · Quiz

Each question can store its prompt, choices and correct option together.

Try it: Add another question and track the prize for each correct answer.
"""

prompt = "Which type holds text?"
options = ["int", "str", "bool"]
print(prompt)
for i in range(len(options)):
    print(i + 1, options[i])
answer = input("Choose 1, 2 or 3: ")
print("Correct!" if answer == "2" else "Try again")
