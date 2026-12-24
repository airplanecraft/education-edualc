"""Check the two independent exercise solutions.
Book: Chapter 14, section 14.4
Run: python -m unittest discover -s tests -p test_ch14_solutions.py
"""
# Covers solutions/ch14_ex1.py and solutions/ch14_ex2.py
import runpy
import unittest
from pathlib import Path

SOLUTIONS = Path(__file__).resolve().parents[1] / "solutions"
today = runpy.run_path(str(SOLUTIONS / "ch14_ex1.py"))["today"]
accepts = runpy.run_path(str(SOLUTIONS / "ch14_ex2.py"))["accepts"]


class SolutionTests(unittest.TestCase):
    def test_delivery(self):
        self.assertTrue(accepts(today))
        self.assertEqual(today([]), [])

    def test_two_faults(self):
        self.assertFalse(accepts(lambda items: today(sorted(items))))
        self.assertFalse(accepts(lambda items: today([item.replace("done", "open") for item in items])))
