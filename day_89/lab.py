"""Day 89 · HTTP error paths

Inject a mock client to check URL parameters and timeout handling
offline. Check status before decoding the body.

Watch out: A server can return HTML on failure, so assuming JSON hides
the original status.

Try it: Simulate a 404 by making raise_for_status raise an HTTPError.
"""

from unittest.mock import Mock
import requests


def find(client, topic):
    response = client.get("https://example.org/search", params={"q": topic}, timeout=5)
    response.raise_for_status()
    return response.json()["total"]


client = Mock()
client.get.return_value.json.return_value = {"total": 2}
print(find(client, "python"))
client.get.side_effect = requests.Timeout()
try:
    find(client, "python")
except requests.Timeout:
    print("Timed out")
