import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parent / "todo.py"


class MenuSmokeTests(unittest.TestCase):
    def run_app(self, stdin_text):
        with tempfile.TemporaryDirectory() as tmp:
            script = Path(tmp) / "todo.py"
            script.write_text(SCRIPT.read_text(encoding="utf-8"), encoding="utf-8")
            return subprocess.run(
                [sys.executable, str(script)],
                input=stdin_text,
                capture_output=True,
                text=True,
                cwd=tmp,
            )

    def test_full_session(self):
        result = self.run_app("1\nBuy milk\n2\n3\n1\n4\n1\ny\n5\n")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("Buy milk", result.stdout)
        self.assertIn("Goodbye!", result.stdout)

    def test_reprompts_on_bad_menu_and_number(self):
        result = self.run_app("9\nabc\n99\n1\nPay rent\n2\n3\n99\n1\n5\n")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("Pay rent", result.stdout)

    def test_delete_confirmation_keeps_task(self):
        result = self.run_app("1\nKeep me\n4\n1\nn\n2\n5\n")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("Keep me", result.stdout)

    def test_bad_data_file_exits_without_writing(self):
        with tempfile.TemporaryDirectory() as tmp:
            script = Path(tmp) / "todo.py"
            script.write_text(SCRIPT.read_text(encoding="utf-8"), encoding="utf-8")
            path = Path(tmp) / "todos.json"
            path.write_text("{bad json", encoding="utf-8")
            before = path.read_text(encoding="utf-8")
            result = subprocess.run(
                [sys.executable, str(script)],
                input="5\n",
                capture_output=True,
                text=True,
                cwd=tmp,
            )
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("Error", result.stdout)
            self.assertEqual(path.read_text(encoding="utf-8"), before)

from todo import (
    DataError,
    load_tasks,
    save_tasks,
    format_tasks,
    add_task,
    find_index,
    mark_done,
    delete_task,
)


class MarkDoneAndDeleteTests(unittest.TestCase):
    def make(self):
        return [{"text": "A", "done": False}, {"text": "B", "done": False}]

    def test_mark_done(self):
        tasks = self.make()
        self.assertEqual(mark_done(tasks, 1), "done")
        self.assertTrue(tasks[0]["done"])
        self.assertFalse(tasks[1]["done"])

    def test_mark_done_out_of_range(self):
        tasks = self.make()
        self.assertEqual(mark_done(tasks, 3), "missing")
        self.assertEqual(len(tasks), 2)

    def test_mark_done_twice_reports_already(self):
        tasks = self.make()
        mark_done(tasks, 1)
        self.assertEqual(mark_done(tasks, 1), "already")

    def test_delete_removes(self):
        tasks = self.make()
        self.assertTrue(delete_task(tasks, 1))
        self.assertEqual([t["text"] for t in tasks], ["B"])

    def test_delete_out_of_range(self):
        tasks = self.make()
        self.assertFalse(delete_task(tasks, 0))
        self.assertEqual(len(tasks), 2)

    def test_delete_last(self):
        tasks = [{"text": "only", "done": False}]
        self.assertTrue(delete_task(tasks, 1))
        self.assertEqual(tasks, [])

    def test_find_index(self):
        tasks = [{"text": "A", "done": False}, {"text": "B", "done": False}]
        self.assertEqual(find_index(tasks, 1), 0)
        self.assertEqual(find_index(tasks, 2), 1)
        self.assertIsNone(find_index(tasks, 0))
        self.assertIsNone(find_index(tasks, 3))

    def test_mark_done_on_empty_list(self):
        tasks: list = []
        self.assertEqual(mark_done(tasks, 1), "missing")
        self.assertEqual(len(tasks), 0)


class FormatAndAddTests(unittest.TestCase):
    def test_format_empty(self):
        self.assertIn("No tasks", format_tasks([]))

    def test_format_numbers_and_marks(self):
        tasks = [{"text": "Buy milk", "done": False}, {"text": "Call dentist", "done": True}]
        out = format_tasks(tasks)
        self.assertIn("1. Buy milk [ ]", out)
        self.assertIn("2. Call dentist [x]", out)
        self.assertIn("2 tasks, 1 done", out)

    def test_add_trims_and_appends(self):
        tasks = []
        self.assertTrue(add_task(tasks, "  Buy milk  "))
        self.assertEqual(tasks, [{"text": "Buy milk", "done": False}])

    def test_add_rejects_blank(self):
        tasks = [{"text": "Buy milk", "done": False}]
        self.assertFalse(add_task(tasks, "   "))
        self.assertEqual(len(tasks), 1)


class LoadTasksTests(unittest.TestCase):
    def test_missing_file_returns_empty_list(self):
        with tempfile.TemporaryDirectory() as tmp:
            self.assertEqual(load_tasks(Path(tmp) / "nope.json"), [])

    def test_valid_file_round_trips(self):
        tasks = [{"text": "Buy milk", "done": False}, {"text": "Call dentist", "done": True}]
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "todos.json"
            save_tasks(tasks, path)
            self.assertEqual(load_tasks(path), tasks)

    def test_invalid_json_raises(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "todos.json"
            path.write_text("{not json", encoding="utf-8")
            with self.assertRaises(DataError):
                load_tasks(path)

    def test_not_a_list_raises(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "todos.json"
            path.write_text('{"text": "x", "done": false}', encoding="utf-8")
            with self.assertRaises(DataError):
                load_tasks(path)

    def test_task_with_wrong_shape_raises(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "todos.json"
            path.write_text('[{"text": "x"}]', encoding="utf-8")
            with self.assertRaises(DataError):
                load_tasks(path)