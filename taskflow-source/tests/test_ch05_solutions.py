"""Check both chapter-five exercises in their own working directory.
Book: Chapter 5, section 5.3
Run: python -m unittest discover
"""
from pathlib import Path
import subprocess
import sys
import unittest


class Exercises(unittest.TestCase):
    def test_solutions(self):
        root = Path(__file__).resolve().parents[1]
        for path, expected in [("solutions/ch05_ex1.py", "reads=1 requests=1 history=0"),
                               ("solutions/ch05_ex2.py", "['read-1-1']")]:
            output = subprocess.check_output([sys.executable, path], cwd=root, text=True)
            self.assertIn(expected, output)
