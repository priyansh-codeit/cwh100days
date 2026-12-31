"""Day 40 · Exercise 4 · Word puzzle

Move the first letter to the end for words of length three or more. Reverse shorter words.

Try it: Add three random letters at both ends of each rotated word.
"""

for word in "we love python".split():
    if len(word) < 3:
        print(word[::-1])
    else:
        print(word[1:] + word[0])
