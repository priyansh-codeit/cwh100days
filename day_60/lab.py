"""Day 60 · Computed properties

One stored temperature is enough. A property converts units in both
directions.

Watch out: Storing Celsius and Fahrenheit separately can make the
readings disagree.

Try it: Check the freezing and boiling points.
"""


class Thermometer:
    def __init__(self, celsius):
        self.celsius = celsius

    @property
    def fahrenheit(self):
        return self.celsius * 1.8 + 32

    @fahrenheit.setter
    def fahrenheit(self, value):
        self.celsius = (value - 32) / 1.8


sensor = Thermometer(0)
print(sensor.fahrenheit)
sensor.fahrenheit = 212
print(sensor.celsius)
