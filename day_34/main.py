"""Day 34 · Dictionary methods

update adds or replaces entries. pop removes an entry and returns its value.

Try it: Loop over items to print each topic beside its score.
"""

scores = {"loops": 7, "sets": 8}
scores.update({"loops": 10, "lists": 6})
print(scores.pop("sets"))
print(scores)
