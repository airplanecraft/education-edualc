"""Run chapter eleven solutions as standalone programs.
Book: Chapter 11, section 11.1
Run: python -m unittest discover -s tests -p test_ch11_solutions.py
"""
# Covers solutions/ch11_ex1.py and solutions/ch11_ex2.py
from pathlib import Path
import subprocess
import sys
import unittest


class Solutions(unittest.TestCase):
    def test_answers(self):
        root = Path(__file__).resolve().parents[1] / "solutions"
        for name, markers in [("ch11_ex1.py", ["FAIL case-17", "added=['convention']"]),
                              ("ch11_ex2.py", ["read-7 read-7", "Narrow the task."])]:
            output = subprocess.check_output([sys.executable, root / name], text=True)
            for marker in markers:
                self.assertIn(marker, output)
