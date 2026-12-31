# Day 100 · Study journal

Which lesson should I revisit today? This command-line app keeps every attempt in
a local SQLite database. A second attempt changes the review date while preserving
the earlier reflection. It takes only the Python standard library.

## Try a session

Run these commands from the repository root. Replace the example note with your own.

```bash
python day_100/main.py status
python day_100/main.py log 30 25 again "I forgot the base case for zero."
python day_100/main.py review
python day_100/main.py log 30 10 confident "I traced factorial(0) and factorial(3)."
python day_100/main.py history factorial
python day_100/main.py export my-journal.md
```

Starting with an empty database, the two entries give **1/100 days practiced,
2 sessions and 35 minutes**. The second entry moves Day 30 out of today's
review queue. The first reflection remains searchable.

| Rating | Review date from the most recent entry |
| --- | --- |
| again | Today |
| practice | In two days |
| confident | In seven days |

## Design decisions

- An attempt is a row. Counting distinct lesson numbers avoids double-counting.
- Dates use the machine's local calendar. The latest inserted row wins, even for two sessions on the same date.
- The default file is `~/.python-study.sqlite3`. Place `--db demo.sqlite3` before each command for a separate practice database. No data is uploaded.
- Export creates a new Markdown file and refuses to replace one. Review notes before publishing them.
- The program tracks self-reported practice. It does not grade submissions or mark days based on file count.

## Extend it

Add a weekly summary grouped by study date. Test a week that crosses a month
boundary and one with no sessions. Keep the original rows unchanged.
