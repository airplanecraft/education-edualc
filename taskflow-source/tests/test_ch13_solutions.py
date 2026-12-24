"""Exercise the independent installation checks.
Book: Chapter 13, section 13.1
Run: python -m unittest discover -s tests -p test_ch13_solutions.py
"""
# Covers solutions/ch13_ex1.py and solutions/ch13_ex2.py
import hashlib
import tempfile
import unittest
from pathlib import Path

from solutions.ch13_ex1 import matches
from solutions.ch13_ex2 import check


class SolutionTests(unittest.TestCase):
    def test_changed_bytes(self):
        with tempfile.TemporaryDirectory() as root:
            path = Path(root) / "candidate"
            path.write_bytes(b"first")
            digest = hashlib.sha256(b"first").hexdigest()
            self.assertTrue(matches(path, digest))
            path.write_bytes(b"other")
            self.assertFalse(matches(path, digest))

    def test_order(self):
        with tempfile.TemporaryDirectory() as root:
            path = Path(root) / "report.py"
            path.write_text("print('T8')")
            self.assertFalse(check(path))
            path.write_text("import sys\nprint(sys.argv[1])")
            self.assertTrue(check(path))
