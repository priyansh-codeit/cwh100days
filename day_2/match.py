"""Try the phrase check from the Jarvis example with typed input."""

from datetime import datetime

query = input("Ask a question: ").lower()

if "the time" in query:
    print("The time is", datetime.now().strftime("%H:%M:%S"))
else:
    print("No match. Try asking 'What is the time?'")
