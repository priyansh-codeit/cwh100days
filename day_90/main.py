"""Day 90 · Exercise 10 · News reader

A news response usually contains a list of article objects. Read titles from sample data first.

Try it: Filter headlines by a topic and handle a missing title.
"""

sample = {"articles": [{"title": "Python club opens"}, {"title": "College sports day"}]}
for article in sample["articles"]:
    print(article["title"])
