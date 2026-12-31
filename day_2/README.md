# Day 02 · Where Python is used

[← Previous day](../day_1/README.md) · [Learning journal](../README.md)

## What I learned

Python can connect different tools in one program. The [Jarvis course example](jarvis.py)
shows how a voice assistant can listen for a question, choose an action and speak a reply.

## Tracing one command

What happens when someone asks “What is the time?”

1. `takeCommand()` records speech and asks Google's speech recognition service for text.
2. `.lower()` converts the result to lowercase so capital letters don't affect the match.
3. The condition `'the time' in query` checks whether those words appear together.
4. `datetime.datetime.now().strftime("%H:%M:%S")` formats the local time.
5. `speak()` reads the answer aloud.

The program checks for a phrase. Asking “What time is it?” means the same thing to
a person, but the words **the time** are missing, so this check fails.

## Try the matching step

Run [the text exercise](match.py) twice, once with each question. It works without
a microphone or extra packages. Can you change the condition to accept both?

## About the original demo

I kept the course script for reference. It uses Windows speech support, a microphone,
online services and the packages `pyttsx3`, `SpeechRecognition`, `PyAudio` and `wikipedia`.
The music and editor paths belong to the example machine. The email settings are
placeholders. Keep real credentials out of the file.
