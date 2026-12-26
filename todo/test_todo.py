import tempfile
import unittest
from pathlib import Path

from todo import DataError, load_tasks, save_tasks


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