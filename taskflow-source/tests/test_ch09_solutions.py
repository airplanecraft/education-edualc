"""Check both chapter nine exercises through their public scripts.
Book: Chapter 9, section 9.1
Run: python -m unittest discover -s tests -p test_ch09_solutions.py
"""
# Covers solutions/ch09_ex1.py and solutions/ch09_ex2.py
from pathlib import Path
import subprocess
import sys
import unittest

from solutions.ch09_ex2 import next_action


class ExerciseTests(unittest.TestCase):
    def test_compare(self):
        root = Path(__file__).resolve().parents[1]
        output = subprocess.check_output([sys.executable, "solutions/ch09_ex1.py"], cwd=root, text=True, input="yes\n" * 3)
        self.assertIn("test_repeated_title", output)
        self.assertIn("True, False", output)

    def test_classify(self):
        self.assertEqual(next_action("finished", 0, []), "inspect discovery")
        self.assertEqual(next_action("timeout", 0, []), "inspect the slow check")
        self.assertIn("restore", next_action("finished", 1, ["case"]))
