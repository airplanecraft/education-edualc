"""Check the teaching bug and the two counterexamples.
Book: Chapter 1, section 1.3
Run: python -m unittest discover -s tests
"""
from pathlib import Path
import subprocess
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]


def exercise(folder, *args):
    return subprocess.check_output([sys.executable, "-B", *args], cwd=ROOT / folder, text=True)


class Chapter1(unittest.TestCase):
    def test_solutions(self):
        for path in ("solutions/ch01_ex1.py", "solutions/ch01_ex2.py"):
            output = exercise(".", path)
            self.assertEqual(output.count("Matches:"), 2)
            self.assertIn("Expected: EMPTY", output)
            self.assertIn("PASS", output)
            if "ex1" in path:
                self.assertEqual(output.count("Matches: T8 T4"), 2)
                self.assertIn("T4 done Print label", output)
            else:
                self.assertEqual(output.count("Matches: T3"), 2)
                self.assertIn("T3 done Export report", output)

    def test_chapter(self):
        for location in ("ch01/start", "ch01/end"):
            exercise(location, "lab.py", "check-start")
            self.assertIn("Matches: T1 T2", exercise(location, "lab.py", "demo"))
            self.assertIn("Matches: T3", exercise(location, "lab.py", "demo", "EXPORT"))
            self.assertIn("taskflow/search.py", exercise(location, "-m", "edualc", "demo"))
            exercise(location, "lab.py", "test")
