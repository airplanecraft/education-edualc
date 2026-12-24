"""Verify both independent practice solutions without network access.
Book: Chapter 2, section 2.1
Run: python -m unittest discover -s tests
"""
import subprocess
import sys
import unittest
from pathlib import Path

CODE = Path(__file__).resolve().parents[1]


class ChatSolutions(unittest.TestCase):
    def test_new_questions(self):
        result = subprocess.run([sys.executable, "solutions/ch02_ex1.py"], cwd=CODE,
                                capture_output=True, text=True, check=True,
                                input="B11 and B3?\nThose two as numbers?\n")
        self.assertIn("Recording mismatch. No request sent.", result.stdout)
        self.assertEqual(result.stdout.count("Recording mismatch. No request sent."), 2)
        self.assertIn("Follow-up:", result.stdout)
        self.assertIn("user B11 and B3?", result.stdout)
        self.assertIn("assistant Local example reply.\nuser Those two as numbers?", result.stdout)

    def test_distinct_errors(self):
        result = subprocess.run([sys.executable, "solutions/ch02_ex2.py"], cwd=CODE,
                                capture_output=True, text=True, check=True)
        self.assertIn("Recording mismatch", result.stderr)
        self.assertIn("request denied (teaching fixture)", result.stdout)
