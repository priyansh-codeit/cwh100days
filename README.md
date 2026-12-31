# 100 Days of Python

[![Python lessons](https://github.com/priyansh-codeit/cwh100days/actions/workflows/python.yml/badge.svg)](https://github.com/priyansh-codeit/cwh100days/actions/workflows/python.yml)

**Priyansh Yadav** · Learning Python with [CodeWithHarry](https://github.com/CodeWithHarry/100-days-of-code-youtube)

I started with two lines of Python that print a greeting and a number. On Day 2,
I looked at how a voice assistant recognizes a question and chooses a response.
Even the simple check for `"the time"` has a surprising limitation. It misses
“What time is it?”

[Start with Day 1](day_1/README.md) · [11 projects](PROJECTS.md) · [46 practice labs](LABS.md) · [Daily index](#daily-lessons) · [Run the examples](#run-the-examples)

## Day 100 · A study journal built with SQLite

[Open the capstone](day_100/README.md) · [Read the code](day_100/main.py) · [See the tests](tests/test_journal.py)

Log a study session, search past reflections and see which topics are due for review.
The journal counts distinct days so that repeating a lesson adds practice time
without inflating progress. Everything stays in a local SQLite file.

```bash
python day_100/main.py status
python day_100/main.py review
```

## Three lessons to explore

- **Why did both lists change?** Compare [identity](day_54/main.py) with [a nested copy](day_54/lab.py).
- **What runs when a task times out?** Start with [two coroutines](day_96/main.py), then trace [cancellation and cleanup](day_96/lab.py).
- **How do you check a parallel calculation?** Compare [a process pool](day_98/main.py) with [a split workload checked against a serial sum](day_98/lab.py).

## How to read this journal

Days 1 and 2 contain my original course material, with added explanations.
Days 3–100 are guided practice for the rest of the course. Each script starts
with the key idea and a **Try it** prompt. The day numbers follow the course
sequence and describe the material available here. I’ll record personal
takeaways in [my learning log](LEARNING_LOG.md) as I work through it.

## Practice projects

Try the challenge first. Then compare your approach with the worked example.
The [project guide](PROJECTS.md) includes commands, sample inputs and edge cases.

| Project | Challenge | Solution | What to check |
| --- | --- | --- | --- |
| Calculator | [Day 7](day_7/main.py) | [Day 8](day_8/main.py) | What if the divisor is zero? |
| Time-based greeting | [Day 15](day_15/main.py) | [Day 26](day_26/main.py) | Do noon and 6 PM switch greetings? |
| Quiz | [Day 27](day_27/main.py) | [Day 39](day_39/main.py) | Does the prize stop growing after a wrong answer? |
| Word puzzle | [Day 40](day_40/main.py) | [Day 47](day_47/main.py) | Can a two-letter word make the round trip? |
| Snake, Water, Gun | [Day 55](day_55/main.py) | [Day 63](day_63/main.py) | Do all nine pairs give the right outcome? |
| Library | [Day 64](day_64/main.py) | [Day 67](day_67/main.py) | Does each shelf have its own list? |
| File organizer | [Day 68](day_68/main.py) | [Day 75](day_75/main.py) | Can a numbered file be overwritten? |
| PDF merger | [Day 76](day_76/main.py) | [Day 82](day_82/main.py) | Are the pages still in order? |
| Spoken shout-outs | [Day 83](day_83/main.py) | [Day 88](day_88/main.py) | Can the text be checked before playback? |
| News reader | [Day 90](day_90/main.py) | [Day 93](day_93/main.py) | What happens when a title is missing? |
| Water reminder | [Day 94](day_94/main.py) | [Day 99](day_99/main.py) | Does the timer stop after the final reminder? |

## Run the examples

Use Python 3.10 or newer. From the repository folder, try these first.

```bash
python day_1/hello.py
python day_2/match.py
python day_39/main.py
```

For the PDF and HTTP lessons, install the extra packages. Run the checks
to verify an expected output fragment for every day and run each extra lab.
The separate unit tests cover the projects and study journal. The
[GitHub Actions workflow](.github/workflows/python.yml) is configured for Python
3.10, 3.12 and 3.13.

```bash
python -m pip install -r requirements.txt
python -m unittest discover -v
python check.py
```

- **Day 2** keeps the [original Windows voice assistant](day_2/jarvis.py) separately. The checks run the text exercise.
- **Days 75 and 82** prompt for real file paths. Use `--demo` for temporary files or in-memory PDFs. Read the [file notes](PROJECTS.md#working-with-files) before renaming files.
- **Day 88** prints by default. For audio, install `pyttsx3` and run `python day_88/main.py --speak` with a working speech engine.
- **Days 89 and 93** use the network only with `--live`. Day 93 reads `NEWS_API_KEY` from the environment for live results.
- **Day 99** uses a short demo interval. Use `--interactive` to set the interval and count.

## Daily lessons

### 01–10 · Getting started

| Day | Lesson | Key idea |
| ---: | --- | --- |
| 01 | [First steps](day_1/README.md) | Print text and numbers, then compare an expression with a quoted string. |
| 02 | [Applications of Python](day_2/README.md) | Trace a spoken question from microphone input to a reply. |
| 03 | [Modules and pip](day_3/main.py) | Python ships with math. Use pip only for packages outside the standard library. |
| 04 | [First program](day_4/main.py) | Python runs statements in order. Each print starts a new line by default. |
| 05 | [Comments and print](day_5/main.py) | A comment is ignored. The sep and end options control spacing and line breaks. |
| 06 | [Variables and types](day_6/main.py) | A name refers to a value. The value has a type that determines what operations work. |
| 07 | [Exercise 1 · Calculator](day_7/main.py) | Operators turn two numbers into a result. Division needs a nonzero divisor. |
| 08 | [Calculator solution](day_8/main.py) | Division gives a quotient, while % returns the remainder. |
| 09 | [Type conversion](day_9/main.py) | Converting text to numbers changes addition from joining strings to arithmetic. |
| 10 | [User input](day_10/main.py) | input returns text even when the user types digits. |

### 11–20 · Strings and control flow

| Day | Lesson | Key idea |
| ---: | --- | --- |
| 11 | [Strings](day_11/main.py) | A string is an ordered sequence of characters. Index zero selects the first one. |
| 12 | [String slicing](day_12/main.py) | The start index is included and the stop index is excluded. |
| 13 | [String methods](day_13/main.py) | Methods like strip and lower return new strings. The original stays unchanged. |
| 14 | [If and else](day_14/main.py) | Only the first branch with a true condition runs. |
| 15 | [Exercise 2 · Greetings](day_15/main.py) | The local hour ranges from 0 to 23. A comparison can select a greeting. |
| 16 | [Match and case](day_16/main.py) | A match statement compares a value against patterns in order. The wildcard catches remaining cases. |
| 17 | [For loops](day_17/main.py) | range stops before its upper bound. Each iteration assigns the next value to i. |
| 18 | [While loops](day_18/main.py) | A while loop checks its condition before every iteration. Updating the counter lets it finish. |
| 19 | [Break and continue](day_19/main.py) | continue skips one iteration. break ends the loop entirely. |
| 20 | [Functions](day_20/main.py) | A function names a reusable calculation. return sends the result back to its caller. |

### 21–30 · Functions and collections

| Day | Lesson | Key idea |
| ---: | --- | --- |
| 21 | [Function arguments](day_21/main.py) | Default arguments supply missing values. Keyword arguments identify parameters by name. |
| 22 | [Lists](day_22/main.py) | Lists keep their order and allow individual items to change. |
| 23 | [List methods](day_23/main.py) | append adds an item. sort changes the list in place and pop removes and returns an item. |
| 24 | [Tuples](day_24/main.py) | A tuple groups values in a fixed order. Unpacking gives each position a name. |
| 25 | [Tuple operations](day_25/main.py) | Concatenation creates a new tuple and leaves the original intact. |
| 26 | [Greeting solution](day_26/main.py) | Using a function makes time boundaries easy to test without waiting for the clock. |
| 27 | [Exercise 3 · Quiz](day_27/main.py) | Each question can store its prompt, choices and correct option together. |
| 28 | [F-strings](day_28/main.py) | Expressions inside braces are evaluated. The format specifier controls decimal places. |
| 29 | [Docstrings](day_29/main.py) | A string at the start of a function becomes its built-in documentation. |
| 30 | [Recursion](day_30/main.py) | Each call solves a smaller problem. A base case stops the chain. |

### 31–40 · Data structures and errors

| Day | Lesson | Key idea |
| ---: | --- | --- |
| 31 | [Sets](day_31/main.py) | A set stores distinct elements without promising their order. |
| 32 | [Set methods](day_32/main.py) | Intersection finds shared items. Difference finds those present only on one side. |
| 33 | [Dictionaries](day_33/main.py) | A dictionary maps unique keys to values. get can supply a fallback for a missing key. |
| 34 | [Dictionary methods](day_34/main.py) | update adds or replaces entries. pop removes an entry and returns its value. |
| 35 | [For with else](day_35/main.py) | The else clause runs when the loop finishes without hitting break. |
| 36 | [Handling exceptions](day_36/main.py) | Catch specific exceptions so invalid text and division by zero get different messages. |
| 37 | [Finally](day_37/main.py) | A finally block runs even when a function returns early. |
| 38 | [Custom errors](day_38/main.py) | A named exception tells callers which rule was broken. |
| 39 | [Quiz solution](day_39/main.py) | A loop reuses the same scoring rules for every question. A wrong answer ends the round. |
| 40 | [Exercise 4 · Word puzzle](day_40/main.py) | Move the first letter to the end for words of length three or more. Reverse shorter words. |

### 41–50 · Environments, modules and files

| Day | Lesson | Key idea |
| ---: | --- | --- |
| 41 | [Conditional expressions](day_41/main.py) | A conditional expression chooses between two values in one assignment. |
| 42 | [Enumerate](day_42/main.py) | enumerate pairs each item with a counter while iterating. |
| 43 | [Virtual environments](day_43/main.py) | A virtual environment keeps project packages separate. The interpreter path shows which Python is running. |
| 44 | [Imports](day_44/main.py) | Importing a module gives it a local name. A direct import brings one member into scope. |
| 45 | [The main guard](day_45/main.py) | The guard runs the demo only when the file is executed directly. |
| 46 | [The os module](day_46/main.py) | os.path joins path components with the correct separator for the operating system. |
| 47 | [Word puzzle solution](day_47/main.py) | Undo the padding before moving the last character back to the front. This is a word game only. |
| 48 | [Local and global names](day_48/main.py) | Assigning inside a function creates a local name unless declared global. |
| 49 | [File input and output](day_49/main.py) | A with block closes the file automatically. A temporary folder keeps this exercise repeatable. |
| 50 | [Reading lines](day_50/main.py) | readline consumes one line. readlines returns the remaining lines as a list. |

### 51–60 · Functions and objects

| Day | Lesson | Key idea |
| ---: | --- | --- |
| 51 | [Seek and tell](day_51/main.py) | tell reports the stream position. seek moves it before the next read. |
| 52 | [Lambda functions](day_52/main.py) | A lambda is a short function. A sorting key selects which part to compare. |
| 53 | [Map, filter and reduce](day_53/main.py) | filter selects values, map transforms them and reduce combines them into one result. |
| 54 | [Identity and equality](day_54/main.py) | Equality compares values. Identity checks whether two names refer to the same object. |
| 55 | [Exercise 5 · Snake, Water, Gun](day_55/main.py) | There are nine possible pairs of moves. Equal moves draw, and each move beats one other move. |
| 56 | [Object-oriented programming](day_56/main.py) | An object combines data with methods that operate on it. A list already works this way. |
| 57 | [Classes and objects](day_57/main.py) | A class defines behavior. Each instance can hold its own data, accessed through self. |
| 58 | [Constructors](day_58/main.py) | Python calls __init__ to set up each new instance with its own starting values. |
| 59 | [Decorators](day_59/main.py) | A decorator wraps a function to add behavior while preserving its result. |
| 60 | [Getters and setters](day_60/main.py) | A property can validate an assignment while keeping normal attribute syntax. |

### 61–70 · Inheritance and class design

| Day | Lesson | Key idea |
| ---: | --- | --- |
| 61 | [Inheritance](day_61/main.py) | A subclass can reuse a parent method and add its own behavior. |
| 62 | [Access conventions](day_62/main.py) | One leading underscore marks internal use. Two trigger name mangling, which does not enforce privacy. |
| 63 | [Snake, Water, Gun solution](day_63/main.py) | A dictionary maps each move to the move it beats. Check draws before comparing the winner. |
| 64 | [Exercise 6 · Library](day_64/main.py) | Each library needs its own list of books. Creating the list in __init__ prevents accidental sharing. |
| 65 | [Static methods](day_65/main.py) | A static method groups a utility with a class without requiring an instance or class argument. |
| 66 | [Class and instance variables](day_66/main.py) | Instances share a class attribute until one assigns its own value under the same name. |
| 67 | [Library solution](day_67/main.py) | Deriving the count from the catalog keeps it accurate after books are added or removed. |
| 68 | [Exercise 7 · Clear the clutter](day_68/main.py) | Select files by extension before generating sequential names. Preview changes first. |
| 69 | [Class methods](day_69/main.py) | A class method receives the class as cls and can update shared settings. |
| 70 | [Alternative constructors](day_70/main.py) | A class method can parse text and return a new instance by calling cls. |

### 71–80 · Special methods and inheritance

| Day | Lesson | Key idea |
| ---: | --- | --- |
| 71 | [Inspecting objects](day_71/main.py) | dir lists attribute names. An instance dictionary shows stored attributes and help displays documentation. |
| 72 | [Using super](day_72/main.py) | super delegates to the next class in the method resolution order, avoiding repeated setup. |
| 73 | [Special methods](day_73/main.py) | Python calls __str__ for readable text and __len__ for len. |
| 74 | [Method overriding](day_74/main.py) | A child class can provide its own version of an inherited method. |
| 75 | [File organizer solution](day_75/main.py) | Sort files for predictable numbering. Check destinations first to avoid overwriting existing files. |
| 76 | [Exercise 8 · Merge PDFs](day_76/main.py) | A PDF writer can assemble pages in order and save the result to a stream. |
| 77 | [Operator overloading](day_77/main.py) | Defining __add__ tells Python what + means for two vectors. |
| 78 | [Single inheritance](day_78/main.py) | One direct parent supplies shared behavior to its child. |
| 79 | [Multiple inheritance](day_79/main.py) | A class can inherit behaviors from two parents. The method resolution order determines lookup priority. |
| 80 | [Multilevel inheritance](day_80/main.py) | A method can pass through several generations of subclasses. |

### 81–90 · Automation and web requests

| Day | Lesson | Key idea |
| ---: | --- | --- |
| 81 | [Hybrid inheritance](day_81/main.py) | Two children of one parent form a hierarchy. Inheriting from both creates a diamond. |
| 82 | [PDF merger solution](day_82/main.py) | Append documents in the requested order. Read the result back to verify the page count. |
| 83 | [Exercise 9 · Shout-outs](day_83/main.py) | A loop can build a spoken message for each name before passing it to a speech engine. |
| 84 | [The time module](day_84/main.py) | Use perf_counter for elapsed time and localtime for the wall clock. |
| 85 | [Command-line utilities](day_85/main.py) | argparse turns command-line text into named arguments and generates help. |
| 86 | [Walrus operator](day_86/main.py) | An assignment expression stores a result and tests it in the same condition. |
| 87 | [Copying with shutil](day_87/main.py) | copy2 copies a file and attempts to preserve metadata. Both paths here are temporary. |
| 88 | [Shout-out solution](day_88/main.py) | Separate the message from the speech engine so the same text can be previewed offline. |
| 89 | [HTTP with requests](day_89/main.py) | Preparing a request shows its URL without sending traffic. A timeout limits waits during live calls. |
| 90 | [Exercise 10 · News reader](day_90/main.py) | A news response usually contains a list of article objects. Read titles from sample data first. |

### 91–100 · Performance, concurrency and review

| Day | Lesson | Key idea |
| ---: | --- | --- |
| 91 | [Generators](day_91/main.py) | yield gives back one result at a time. The next request resumes the function where it paused. |
| 92 | [Function caching](day_92/main.py) | A cache reuses earlier results for the same arguments. Hits count calls that avoided recalculation. |
| 93 | [News reader solution](day_93/main.py) | Keep fetching separate from filtering so a sample response can test the same logic offline. |
| 94 | [Exercise 11 · Water reminder](day_94/main.py) | A timer waits before showing a reminder. Keep delays short while testing. |
| 95 | [Regular expressions](day_95/main.py) | A raw string keeps backslashes intact. A capture group extracts just the digits following Day. |
| 96 | [AsyncIO](day_96/main.py) | await lets another coroutine make progress while the first waits. gather returns results in input order. |
| 97 | [Multithreading](day_97/main.py) | A thread pool can overlap waiting tasks. map collects results in the original order. |
| 98 | [Multiprocessing](day_98/main.py) | Processes have separate interpreters. A main guard prevents child processes from starting new pools on import. |
| 99 | [Water reminder solution](day_99/main.py) | A bounded loop stops after the requested number of reminders. The interval is in seconds. |
| 100 | [SQLite study journal](day_100/README.md) | Store attempts, schedule reviews, search reflections and export Markdown. |
