"""Day 100 · Study journal

A study session is an event. Keep each event so a second attempt never erases
the first. Compute progress from distinct days and review dates from the latest
attempt on each day.

Try it: Log the same day twice. Compare the session count with the day count.
"""

import argparse
from contextlib import closing
from datetime import date, timedelta
from pathlib import Path
import sqlite3

DEFAULT_DB = Path.home() / ".python-study.sqlite3"
INTERVALS = {"again": 0, "practice": 2, "confident": 7}


def initialize(db):
    db.row_factory = sqlite3.Row
    db.execute("""CREATE TABLE IF NOT EXISTS sessions (
        id INTEGER PRIMARY KEY,
        day INTEGER NOT NULL CHECK(day BETWEEN 1 AND 100),
        studied TEXT NOT NULL,
        minutes INTEGER NOT NULL CHECK(minutes BETWEEN 1 AND 1440),
        rating TEXT NOT NULL,
        due TEXT NOT NULL,
        note TEXT NOT NULL
    )""")


def record(db, day, minutes, rating, note, today):
    if not 1 <= day <= 100 or not 1 <= minutes <= 1440:
        raise ValueError("Use day 1–100 and 1–1440 minutes.")
    if rating not in INTERVALS or not note.strip():
        raise ValueError("Choose a valid rating and write a reflection.")
    due = today + timedelta(days=INTERVALS[rating])
    with db:
        db.execute(
            """INSERT INTO sessions(day, studied, minutes, rating, due, note)
               VALUES(?, ?, ?, ?, ?, ?)""",
            (day, today.isoformat(), minutes, rating, due.isoformat(), note.strip()),
        )
    return due


def summary(db):
    return tuple(
        db.execute(
            "SELECT COUNT(DISTINCT day), COUNT(*), COALESCE(SUM(minutes),0) FROM sessions"
        ).fetchone()
    )


def reviews(db, today):
    # The latest attempt supersedes older reminders for the same lesson.
    return db.execute(
        """SELECT * FROM sessions
        WHERE id IN (SELECT MAX(id) FROM sessions GROUP BY day)
        AND due <= ? ORDER BY due, day""",
        (today.isoformat(),),
    ).fetchall()


def history(db, term=""):
    for row in db.execute("SELECT * FROM sessions ORDER BY id DESC"):
        if term.casefold() in row["note"].casefold():
            yield row


def report(db):
    days, sessions, minutes = summary(db)
    yield f"{days}/100 days practiced · {sessions} sessions · {minutes} minutes"
    seen = {row["day"] for row in history(db)}
    next_day = next((i for i in range(1, 101) if i not in seen), None)
    if next_day:
        yield f"Next unlogged lesson: Day {next_day}"


def export(db, path):
    # Exclusive creation protects existing journal files.
    with path.open("x", encoding="utf-8") as file:
        print("# Python study journal\n", *report(db), sep="\n", file=file)
        for row in history(db):
            print(f"\n## Day {row['day']} · {row['studied']}\n", file=file)
            print(f"{row['minutes']} minutes · {row['rating']}\n", file=file)
            print(row["note"], file=file)


def main():
    parser = argparse.ArgumentParser(
        description="Track Python practice and plan reviews."
    )
    parser.add_argument("--db", default=str(DEFAULT_DB), help="SQLite file or :memory:")
    commands = parser.add_subparsers(dest="command")
    commands.add_parser("status", help="Show progress and the next lesson")
    log = commands.add_parser("log", help="Save one study session")
    log.add_argument("day", type=int)
    log.add_argument("minutes", type=int)
    log.add_argument("rating", choices=INTERVALS)
    log.add_argument("note", help="Quote your reflection")
    commands.add_parser("review", help="List lessons due today or earlier")
    search = commands.add_parser("history", help="Search previous reflections")
    search.add_argument("term", nargs="?", default="")
    commands.add_parser("export", help="Write a new Markdown file").add_argument(
        "path", type=Path
    )
    args = parser.parse_args()
    today = date.today()
    try:
        with closing(sqlite3.connect(args.db)) as db:
            initialize(db)
            if args.command == "log":
                due = record(db, args.day, args.minutes, args.rating, args.note, today)
                print(f"Day {args.day} saved. Review on {due}.")
            elif args.command == "review":
                rows = reviews(db, today)
                if not rows:
                    print("No reviews due.")
                for row in rows:
                    print(f"{row['due']} · Day {row['day']} · {row['note']}")
            elif args.command == "history":
                rows = list(history(db, args.term))
                if not rows:
                    print("No matching sessions.")
                for row in rows:
                    print(
                        f"{row['studied']} · Day {row['day']} · {row['minutes']} min · {row['note']}"
                    )
            elif args.command == "export":
                export(db, args.path)
                print("Saved", args.path)
            else:
                print(*report(db), sep="\n")
                print(f"Reviews due: {len(reviews(db,today))}")
                print("Use --help for log, history, review and export.")
    except (ValueError, OSError, sqlite3.Error) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
