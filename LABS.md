# Python practice labs

Run a lab from the repository root with `python day_59/lab.py`, replacing 59 with its day. Read the question, predict the output, then change one input. Compare with the first example if the result surprises you.

## Recursion and errors

### Day 30 · Recursive search

[First example](day_30/main.py) · [Worked example](day_30/lab.py)

Each call removes one level of nesting. A number is already a complete answer.

**Common mistake** — Calling the function with the same list forever eventually hits the recursion limit.

**Practice** — What does an empty list contribute?

### Day 36 · Parsing rows

[First example](day_36/main.py) · [Worked example](day_36/lab.py)

Keep the try block around the conversion so valid rows survive an invalid one.

**Common mistake** — Catching every exception can hide a typo in the calculation.

**Practice** — Report the bad line number alongside the value.

### Day 37 · Resource cleanup

[First example](day_37/main.py) · [Worked example](day_37/lab.py)

A return still triggers finally. The caller sees the result only after cleanup.

**Common mistake** — A return inside finally can swallow a pending exception.

**Practice** — Raise an error in the try block and observe cleanup.

### Day 38 · Domain errors

[First example](day_38/main.py) · [Worked example](day_38/lab.py)

A specific exception lets callers handle an invalid balance separately from parsing errors.

**Common mistake** — Changing state before validation can leave an invalid balance.

**Practice** — Check a withdrawal equal to the balance.

## Modules, files and functions

### Day 43 · Package locations

[First example](day_43/main.py) · [Worked example](day_43/lab.py)

The interpreter and its install directory explain where packages will be found.

**Common mistake** — A standalone pip command can refer to a different Python installation.

**Practice** — Compare these paths before and after activating a virtual environment.

### Day 44 · Dynamic imports

[First example](day_44/main.py) · [Worked example](day_44/lab.py)

Import a named standard module and look up a known function on it.

**Common mistake** — A local file named math.py can shadow the module you expect.

**Practice** — Replace sqrt with factorial and use an integer.

### Day 45 · Import behavior

[First example](day_45/main.py) · [Worked example](day_45/lab.py)

Run the same file under a module name and as a script. Only the latter enters the guard.

**Common mistake** — An unguarded prompt blocks every importer.

**Practice** — Add a print above the guard and count how often it runs.

### Day 46 · Environment settings

[First example](day_46/main.py) · [Worked example](day_46/lab.py)

An environment variable can override a default without editing code.

**Common mistake** — Environment values arrive as strings even when they look numeric.

**Practice** — Set STUDY_MINUTES to 45 and compare the output.

### Day 48 · Enclosing scope

[First example](day_48/main.py) · [Worked example](day_48/lab.py)

A closure keeps its own running total between calls. Each factory call creates a new total.

**Common mistake** — Without nonlocal the assignment makes count local to add.

**Practice** — Create two counters and interleave their calls.

### Day 49 · Appending a journal

[First example](day_49/main.py) · [Worked example](day_49/lab.py)

Append mode keeps earlier entries. Reopening the file demonstrates persistence.

**Common mistake** — Opening in write mode on every iteration truncates older entries.

**Practice** — Compare append mode with write mode in this temporary folder.

### Day 50 · Stream a CSV

[First example](day_50/main.py) · [Worked example](day_50/lab.py)

DictReader uses the first row for keys. Iterating processes a row at a time.

**Common mistake** — Splitting on commas breaks quoted fields containing a comma.

**Practice** — Compute the total minutes.

### Day 51 · Random access

[First example](day_51/main.py) · [Worked example](day_51/lab.py)

A negative offset relative to the end finds the last record without reading the whole file.

**Common mistake** — Text streams have restrictions on relative seeks. Use bytes for byte offsets.

**Practice** — Read the first three bytes again.

### Day 52 · Tie-breaking keys

[First example](day_52/main.py) · [Worked example](day_52/lab.py)

Python compares tuple elements left to right. Negating the score puts higher scores first.

**Common mistake** — Using reverse on the entire tuple reverses alphabetical order too.

**Practice** — Add a third equal score and predict its position.

### Day 53 · Lazy pipelines

[First example](day_53/main.py) · [Worked example](day_53/lab.py)

Mapping produces an iterator. A reduction consumes it so a second pass has no values left.

**Common mistake** — Counting the iterator first can empty it before processing.

**Practice** — Use a list when both passes need values.

### Day 54 · Nested copies

[First example](day_54/main.py) · [Worked example](day_54/lab.py)

A shallow copy creates a new outer list and shares inner lists.

**Common mistake** — Copying only the outer container leaves mutations visible in both copies.

**Practice** — Print the identity of the first row in each copy.

## Objects and class design

### Day 56 · Model a study session

[First example](day_56/main.py) · [Worked example](day_56/lab.py)

A session groups a timer with the operation that updates it. Two sessions own separate totals.

**Common mistake** — A single global timer mixes unrelated sessions.

**Practice** — Add a reset method to one session.

### Day 57 · Object collaboration

[First example](day_57/main.py) · [Worked example](day_57/lab.py)

One object can delegate a calculation to another instead of duplicating its logic.

**Common mistake** — Storing only a copied price makes later changes invisible.

**Practice** — Change the book price after creating the order.

### Day 58 · Constructor defaults

[First example](day_58/main.py) · [Worked example](day_58/lab.py)

Create a fresh list for each notebook when no entries are provided.

**Common mistake** — A list used directly as a default is shared across calls.

**Practice** — Pass an existing list and verify that editing the notebook leaves it unchanged.

### Day 59 · Counting calls

[First example](day_59/main.py) · [Worked example](day_59/lab.py)

A closure can hold state for one decorated function. wraps preserves the original name.

**Common mistake** — Forgetting to return the result makes the caller receive None.

**Practice** — Decorate a second function and compare independent counts.

### Day 60 · Computed properties

[First example](day_60/main.py) · [Worked example](day_60/lab.py)

One stored temperature is enough. A property converts units in both directions.

**Common mistake** — Storing Celsius and Fahrenheit separately can make the readings disagree.

**Practice** — Check the freezing and boiling points.

### Day 61 · Reuse base behavior

[First example](day_61/main.py) · [Worked example](day_61/lab.py)

A child specializes the output while delegating common formatting to the parent.

**Common mistake** — Copying the parent implementation leaves two places to fix.

**Practice** — Add another subclass for a warning.

### Day 62 · Protecting state

[First example](day_62/main.py) · [Worked example](day_62/lab.py)

Expose a tuple snapshot of string entries so a caller cannot append through the public view.

**Common mistake** — Returning the internal list lets callers bypass validation.

**Practice** — Save a snapshot, add another entry and compare the two views.

### Day 65 · Validation helpers

[First example](day_65/main.py) · [Worked example](day_65/lab.py)

A static method checks syntax independently of any one instance.

**Common mistake** — A static method receives no automatic self or cls argument.

**Practice** — Reject titles longer than 30 characters.

### Day 66 · Shared state

[First example](day_66/main.py) · [Worked example](day_66/lab.py)

Class attributes suit shared constants. Per-student lists belong on instances.

**Common mistake** — Appending to a class list changes what every student sees.

**Practice** — Predict the effect of moving topics outside the constructor.

### Day 69 · Subclass configuration

[First example](day_69/main.py) · [Worked example](day_69/lab.py)

Assigning through cls lets a subclass override an inherited setting without changing the parent.

**Common mistake** — Hard-coding the parent name always changes the parent.

**Practice** — Set a separate limit for a second subclass.

### Day 70 · Construct from JSON

[First example](day_70/main.py) · [Worked example](day_70/lab.py)

A class method turns a serialized object into a typed instance. Calling cls preserves subclasses.

**Common mistake** — Returning a fixed base type discards the subclass.

**Practice** — Handle an input that lacks minutes.

### Day 71 · Inspect a signature

[First example](day_71/main.py) · [Worked example](day_71/lab.py)

inspect.signature reveals defaults and keyword-only parameters without running the function.

**Common mistake** — Calling a function just to inspect it can trigger side effects.

**Practice** — Try binding the second argument positionally.

### Day 72 · Cooperative calls

[First example](day_72/main.py) · [Worked example](day_72/lab.py)

super follows the actual lookup order. Each participating class contributes once.

**Common mistake** — Calling a parent by name bypasses other classes in a combined hierarchy.

**Practice** — Swap the two mixins and predict the label.

### Day 73 · Container protocol

[First example](day_73/main.py) · [Worked example](day_73/lab.py)

Implementing iteration and membership makes a custom object work with list and in.

**Common mistake** — Returning a list directly from __iter__ fails because it must return an iterator.

**Practice** — Add __len__ and test an empty object.

### Day 74 · Polymorphic pricing

[First example](day_74/main.py) · [Worked example](day_74/lab.py)

The same total method can apply different discount policies without checking object types.

**Common mistake** — Changing the argument list in a subclass can break callers.

**Practice** — Add a capped discount and test all policies in a loop.

## Operators and inheritance

### Day 77 · Combining durations

[First example](day_77/main.py) · [Worked example](day_77/lab.py)

Return a new value when adding two durations. NotImplemented gives Python a chance to try the other operand.

**Common mistake** — Mutating the left operand makes an ordinary addition unexpectedly change it.

**Practice** — Test the original values after adding.

### Day 78 · Specializing a report

[First example](day_78/main.py) · [Worked example](day_78/lab.py)

A summary is a report with a shorter rendering rule. Existing callers can use either type.

**Common mistake** — An unrelated class should hold a report as a field instead of inheriting it.

**Practice** — Handle a report with no lines.

### Day 79 · Combining mixins

[First example](day_79/main.py) · [Worked example](day_79/lab.py)

Small mixins add independent export methods to a single record.

**Common mistake** — Overlapping method names make the base order significant.

**Practice** — Add a third method for uppercase text.

### Day 80 · Extending a calculation

[First example](day_80/main.py) · [Worked example](day_80/lab.py)

Each level delegates the existing score and contributes one rule.

**Common mistake** — Skipping super loses bonuses accumulated earlier in the chain.

**Practice** — Predict the result when the base score is 98.

### Day 81 · Diamond lookup

[First example](day_81/main.py) · [Worked example](day_81/lab.py)

Two sibling classes extend a shared base. The combined class visits the base once through super.

**Common mistake** — Calling both parent methods manually can execute the shared base twice.

**Practice** — Reverse the base order and trace the result.

## Utilities and HTTP

### Day 84 · Clock selection

[First example](day_84/main.py) · [Worked example](day_84/lab.py)

Use monotonic time for deadlines and wall time for calendar dates. A supplied clock makes the deadline test deterministic.

**Common mistake** — Subtracting wall clock timestamps can be misleading if the system clock changes.

**Practice** — Test the exact expiry instant.

### Day 85 · Command validation

[First example](day_85/main.py) · [Worked example](day_85/lab.py)

Parsing an explicit argument list tests the command without changing the process arguments.

**Common mistake** — Converting numbers with int alone accepts negative values too.

**Practice** — Add a verbose flag and inspect the parsed namespace.

### Day 86 · Reuse a match

[First example](day_86/main.py) · [Worked example](day_86/lab.py)

A match object is useful both as a condition and as a source of captured values.

**Common mistake** — Assigning the result of a comparison instead of the match leaves a boolean.

**Practice** — Add a line with no digits.

### Day 87 · Archive a directory

[First example](day_87/main.py) · [Worked example](day_87/lab.py)

The archive base name and source folder have separate roles. Read the member list before sharing.

**Common mistake** — Putting the archive inside the source directory can include unintended files.

**Practice** — Add a second file and inspect the member list.

### Day 89 · HTTP error paths

[First example](day_89/main.py) · [Worked example](day_89/lab.py)

Inject a mock client to check URL parameters and timeout handling offline. Check status before decoding the body.

**Common mistake** — A server can return HTML on failure, so assuming JSON hides the original status.

**Practice** — Simulate a 404 by making raise_for_status raise an HTTPError.

## Iteration and concurrency

### Day 91 · Streaming batches

[First example](day_91/main.py) · [Worked example](day_91/lab.py)

A generator can group values without storing the whole stream. The final batch may be shorter.

**Common mistake** — Dropping the final partial group loses data.

**Practice** — Try an empty iterable and a batch size of one.

### Day 92 · Bounded caches

[First example](day_92/main.py) · [Worked example](day_92/lab.py)

A least-recently-used cache evicts older keys. The sequence below promotes a before c displaces b.

**Common mistake** — Caching a changing external value can serve stale data.

**Practice** — Compare hits for cache sizes one and three.

### Day 95 · Named captures

[First example](day_95/main.py) · [Worked example](day_95/lab.py)

fullmatch validates a whole record. Named groups make extracted values readable.

**Common mistake** — A search can accept a valid fragment inside a malformed line.

**Practice** — Reject values above Day 100 after converting the digits.

### Day 96 · Timeouts and cleanup

[First example](day_96/main.py) · [Worked example](day_96/lab.py)

wait_for cancels an unfinished coroutine when time runs out. finally runs while it unwinds.

**Common mistake** — Blocking sleep inside a coroutine stops other tasks from running.

**Practice** — Set the event before waiting to test the successful path.

### Day 97 · Isolate worker errors

[First example](day_97/main.py) · [Worked example](day_97/lab.py)

Each future owns one result or exception. Reading results individually allows other jobs to finish.

**Common mistake** — Submitting tasks without collecting results can hide worker exceptions.

**Practice** — Add a second invalid value and count successful jobs.

### Day 98 · Parallel reduction

[First example](day_98/main.py) · [Worked example](day_98/lab.py)

Each process handles a separate range and returns a partial sum. The parent combines the results and checks them against a serial calculation.

**Common mistake** — Overlapping chunk boundaries count some values twice. Keep workers at module scope for spawn.

**Practice** — Use an odd length and verify the last value is included.
