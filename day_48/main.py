"""Day 48 · Local and global names

Assigning inside a function creates a local name unless declared global.

Try it: Return the local value and assign it outside the function.
"""

score = 10


def practice():
    score = 20
    print("Local:", score)


practice()
print("Global:", score)
