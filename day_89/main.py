"""Day 89 · HTTP with requests

Preparing a request shows its URL without sending traffic. A timeout limits waits during live calls.

Try it: Pass --live to fetch public Python package metadata.
"""

import argparse
import requests

parser = argparse.ArgumentParser()
parser.add_argument("--live", action="store_true")
args = parser.parse_args()
url = "https://pypi.org/pypi/requests/json"
print(requests.Request("GET", url).prepare().url)
if args.live:
    response = requests.get(url, timeout=10)
    response.raise_for_status()
    print(response.json()["info"]["version"])
