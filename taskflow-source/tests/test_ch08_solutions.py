"""Verify the two edit exercises on private copies.
Book: Chapter 8, section 8.4
Run: python -m unittest discover -s tests -p test_ch08_solutions.py
"""
# Covers solutions/ch08_ex1.py and solutions/ch08_ex2.py
from pathlib import Path
import runpy
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
END = ROOT / "ch08/end"
Editor = runpy.run_path(str(END / "edualc/edit.py"))["Editor"]
old = 'if query.lower() in task["title"].lower():'
new = old[:-1] + ' and task["status"] == "open":'


class Solutions(unittest.TestCase):
    def test_exercises(self):
        for number, name in [(1, "redo"), (2, "conflict")]:
            with tempfile.TemporaryDirectory() as root:
                e = Editor(root, "search.py")
                original = (END / "taskflow/search.py").read_bytes()
                e.path.write_bytes(original)
                solution = runpy.run_path(str(ROOT / f"solutions/ch08_ex{number}.py"))[name]
                result = solution(e, old, new)
                if number == 1:
                    search = runpy.run_path(str(e.path))["search"]
                    tasks = [dict(id=i, title="Login", status=s) for i, s in
                             [("T90", "open"), ("T2", "done"), ("T40", "open")]]
                    self.assertEqual(search(tasks, "LOGIN"), ["T90", "T40"])
                else:
                    self.assertIn("changed", result)
                    self.assertEqual(e.path.read_bytes(), original + b"# reader edit\n")
