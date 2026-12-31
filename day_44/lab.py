"""Day 44 · Dynamic imports

Import a named standard module and look up a known function on it.

Watch out: A local file named math.py can shadow the module you
expect.

Try it: Replace sqrt with factorial and use an integer.
"""

from importlib import import_module

module = import_module("math")
print(module.__name__, module.sqrt(49))
