"""Run the independent practice solutions and both checkpoints.
Book: Chapter 3, section 3.1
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


class Chapter3(unittest.TestCase):
    def test_solutions(self):
        for path in ("solutions/ch03_ex1.py", "solutions/ch03_ex2.py"):
            self.assertTrue(exercise(".", path).strip())

    def test_chapter(self):
        exercise("ch03/start", "lab.py", "check-start")
        exercise("ch03/end", "lab.py", "test")
