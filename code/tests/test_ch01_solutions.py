"""Run the independent practice solutions and both checkpoints.
Book: Chapter 1, section 1.1
Run: python -m unittest discover -s tests
"""
from pathlib import Path
import os
import subprocess
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]


def exercise(folder, *arguments):
    return subprocess.run([sys.executable, "-B", *arguments], cwd=ROOT / folder,
                          env=dict(os.environ, OFFLINE="1"), timeout=15,
                          capture_output=True, text=True, check=True).stdout


class Chapter1(unittest.TestCase):
    def test_solutions(self):
        first = exercise(".", "solutions/ch01_ex1.py")
        self.assertIn("rule=A4, text=A21, called=A21", first)
        second = exercise(".", "solutions/ch01_ex2.py")
        self.assertIn("rule=A3, text=A3, called=A3", second)
        self.assertIn("rule=A3, text=A20, called=A20", second)

    def test_chapter(self):
        exercise("ch01/start", "lab.py", "check-start")
        exercise("ch01/end", "lab.py", "test")
