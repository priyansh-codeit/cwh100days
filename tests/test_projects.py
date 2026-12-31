from itertools import product
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

from pypdf import PdfReader
from day_8.main import calculate
from day_26.main import greeting
from day_39.main import play
from day_47.main import transform, encode, decode
from day_63.main import result
from day_67.main import Library
from day_75.main import plan, apply
from day_82.main import merge_files, sample
from day_88.main import messages
from day_93.main import headlines, fetch


class ProjectTests(unittest.TestCase):
    def test_calculator(self):
        for op, answer in zip("+-*/%", [11, 5, 24, 8 / 3, 2]):
            self.assertEqual(calculate(8, op, 3), answer)
        with self.assertRaises(ZeroDivisionError):
            calculate(2, "/", 0)
        with self.assertRaises(ValueError):
            calculate(2, "?", 0)

    def test_greeting_boundaries(self):
        for hour, part in [
            (0, "morning"),
            (11, "morning"),
            (12, "afternoon"),
            (17, "afternoon"),
            (18, "evening"),
            (23, "evening"),
        ]:
            self.assertEqual(greeting(hour), "Good " + part)

    @patch("builtins.print")
    def test_quiz(self, _):
        for answers, prize in [
            (["q"], 0),
            (["2", "1"], 100),
            (["oops", "2", "3", "2", "1", "3"], 1600),
        ]:
            with patch("builtins.input", side_effect=answers):
                self.assertEqual(play(), prize)

    def test_round_trip(self):
        for text in ["", "a bc def", "  Hi  Python!\tभारत\n"]:
            self.assertEqual(transform(transform(text, encode), decode), text)
        with self.assertRaises(ValueError):
            decode("short")

    def test_all_moves(self):
        moves = ["snake", "water", "gun"]
        actual = [result(a, b) for a, b in product(moves, repeat=2)]
        self.assertEqual(
            actual,
            ["Draw", "Win", "Loss", "Loss", "Draw", "Win", "Win", "Loss", "Draw"],
        )

    def test_library(self):
        shelf = Library()
        shelf.update("add", "Python")
        shelf.update("borrow", "PYTHON")
        for action in ["borrow", "remove", "add"]:
            with self.assertRaises(ValueError):
                shelf.update(action, "Python")
        self.assertEqual(list(shelf.search("yth")), ["Python · on loan"])
        shelf.update("return", "python")
        shelf.update("remove", "Python")
        self.assertEqual(shelf.count, 0)

    def test_organizer_collision_after_preview(self):
        with tempfile.TemporaryDirectory() as temp:
            folder = Path(temp)
            source = folder / "photo.PNG"
            source.write_bytes(b"original")
            changes = plan(folder)
            target = folder / "1.png"
            target.write_bytes(b"existing")
            with self.assertRaises(FileExistsError):
                apply(changes)
            self.assertEqual(target.read_bytes(), b"existing")
            self.assertEqual(source.read_bytes(), b"original")

    def test_merge_order_and_existing_destination(self):
        with tempfile.TemporaryDirectory() as temp:
            folder = Path(temp)
            sources = [folder / "a.pdf", folder / "b.pdf"]
            for path, width in zip(sources, [420, 210]):
                path.write_bytes(sample(width).getvalue())
            dest = folder / "out.pdf"
            self.assertEqual(merge_files(sources, dest), 2)
            with self.assertRaises(FileExistsError):
                merge_files(sources, dest)
            self.assertEqual(
                [float(p.mediabox.width) for p in PdfReader(str(dest)).pages],
                [420, 210],
            )

    def test_names(self):
        self.assertEqual(list(messages(["  ", " Lee "])), ["Shout-out to Lee!"])

    @patch("requests.get")
    def test_news_offline(self, get):
        get.return_value.json.return_value = {
            "articles": [{}, {"title": None}, {"title": "Python news"}]
        }
        self.assertEqual(
            list(headlines(fetch("python", "example"), "PYTHON")), ["Python news"]
        )
        get.return_value.raise_for_status.assert_called_once()
        self.assertEqual(get.call_args.kwargs["timeout"], 10)

    def test_reminder(self):
        script = Path(__file__).resolve().parents[1] / "day_99" / "main.py"
        for value, code in [("nan", 2), ("-1", 2), ("0.001", 0)]:
            output = subprocess.run(
                [sys.executable, "-X", "utf8", str(script), "--interactive"],
                input=f"{value}\n2\n",
                encoding="utf-8",
                capture_output=True,
                timeout=5,
            )
            self.assertEqual(output.returncode, code)
            self.assertEqual(
                output.stdout.count("Time for water!"), 2 if code == 0 else 0
            )
