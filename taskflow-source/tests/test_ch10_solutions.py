"""Run both chapter ten solutions as readers do.
Book: Chapter 10, section 10.1
Run: python -m unittest discover -s tests -p test_ch10_solutions.py
"""
# Covers solutions/ch10_ex1.py and solutions/ch10_ex2.py
from pathlib import Path
import subprocess
import sys
import unittest


class SolutionTest(unittest.TestCase):
    def test_solutions(self):
        root = Path(__file__).resolve().parents[1]
        for number, markers in [(1, ["source=reports/EDUALC.md", "source=archive/EDUALC.md"]),
                                (2, ["Answer: 2", "Deliver: False"])]:
            output = subprocess.check_output([sys.executable, root / f"solutions/ch10_ex{number}.py"],
                                             text=True)
            for marker in markers:
                self.assertIn(marker, output)
