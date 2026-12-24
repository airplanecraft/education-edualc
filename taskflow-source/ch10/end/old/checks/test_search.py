"""Check the public TaskFlow search result.
Book: Chapter 9, section 9.1
Run: python -B -m unittest discover -s checks
"""
import json
from pathlib import Path
import unittest

from taskflow.search import search


class SearchTests(unittest.TestCase):
    tasks = json.loads(Path("taskflow/tasks.json").read_text(encoding="utf-8"))

    # region: first
    def test_open_export(self):
        self.assertEqual(search(self.tasks, "EXPORT"), ["T3"])

    # endregion

    def test_no_match(self):
        self.assertEqual(search(self.tasks, "paper"), [])

    def test_hide_done_login(self):
        self.assertEqual(search(self.tasks, "Login"), ["T2"])

    def test_keep_input_order(self):
        tasks = [{"id": key, "title": "Report", "status": status}
                 for key, status in [("T9", "open"), ("T6", "done"), ("T4", "open")]]
        self.assertEqual(search(tasks, "report"), ["T9", "T4"])
