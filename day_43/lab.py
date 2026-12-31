"""Day 43 · Package locations

The interpreter and its install directory explain where packages will
be found.

Watch out: A standalone pip command can refer to a different Python
installation.

Try it: Compare these paths before and after activating a virtual
environment.
"""

import sys, sysconfig

print(sys.executable)
print(sysconfig.get_path("purelib"))
