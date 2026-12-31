from datetime import date, timedelta
from pathlib import Path
import sqlite3
import tempfile
import unittest

from day_100 import main as journal

TODAY = date(2026, 12, 31)


class JournalTests(unittest.TestCase):
    def setUp(self):
        self.db = sqlite3.connect(":memory:")
        self.addCleanup(self.db.close)
        journal.initialize(self.db)

    def test_empty(self):
        self.assertEqual(journal.summary(self.db), (0, 0, 0))
        self.assertEqual(journal.reviews(self.db, TODAY), [])

    def test_repeat_preserves_history_and_updates_due_date(self):
        journal.record(self.db, 30, 25, "again", "base case", TODAY)
        self.assertEqual(len(journal.reviews(self.db, TODAY)), 1)
        journal.record(self.db, 30, 10, "confident", "factorial", TODAY)
        self.assertEqual(journal.summary(self.db), (1, 2, 35))
        self.assertFalse(journal.reviews(self.db, TODAY + timedelta(days=6)))
        self.assertEqual(
            journal.reviews(self.db, date(2027, 1, 7))[0]["note"], "factorial"
        )
        self.assertEqual(next(journal.history(self.db, "BASE"))["minutes"], 25)

    def test_reject_invalid_sessions(self):
        for values in [
            (0, 2, "again", "x"),
            (101, 1, "again", "x"),
            (1, 0, "again", "x"),
            (1, 2, "invalid", "x"),
            (1, 2, "again", " "),
        ]:
            with self.subTest(values=values), self.assertRaises(ValueError):
                journal.record(self.db, *values, TODAY)
        self.assertEqual(journal.summary(self.db), (0, 0, 0))

    def test_export_preserves_existing_file(self):
        journal.record(self.db, 100, 15, "practice", "Today's note 🐍", TODAY)
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "notes.md"
            journal.export(self.db, path)
            with self.assertRaises(FileExistsError):
                journal.export(self.db, path)
            self.assertIn("Today's note 🐍", path.read_text(encoding="utf-8"))
