"""Verify ch12_ex1.py and ch12_ex2.py against independent expectations.
Book: Chapter 12, section 12.1
Run: python -m unittest discover -s tests -p test_ch12_solutions.py
"""
# Covers solutions/ch12_ex1.py and solutions/ch12_ex2.py
# Covers solutions/ch12_ex1.py and solutions/ch12_ex2.py
import subprocess
import sys
import ast
import unittest
from pathlib import Path

SOLUTIONS = Path(__file__).resolve().parents[1] / "solutions"


class SolutionTests(unittest.TestCase):
    def test_pairing(self):
        result = subprocess.check_output([sys.executable, SOLUTIONS / "ch12_ex1.py"], text=True)
        self.assertEqual(result.strip(), "(['a', 'b'], ['a', 'b'], 2)")

    def test_destinations(self):
        output = subprocess.check_output([sys.executable, SOLUTIONS / "ch12_ex2.py"], text=True)
        self.assertEqual(ast.literal_eval(output), [("api.anthropic.com", "fake-green"),
                                          ("api.deepseek.com", "fake-blue")])
