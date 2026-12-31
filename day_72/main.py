"""Day 72 · Using super

super delegates to the next class in the method resolution order, avoiding repeated setup.

Try it: Add a duration to the child class.
"""


class Lesson:
    def __init__(self, title):
        self.title = title


class Video(Lesson):
    def __init__(self, title, url):
        super().__init__(title)
        self.url = url


video = Video("Python", "https://www.python.org/")
print(video.title, video.url)
