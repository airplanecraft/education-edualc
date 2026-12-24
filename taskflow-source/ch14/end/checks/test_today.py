"""Verify the public function and terminal interface.
Book: Chapter 14, section 14.3
Run: python -m unittest discover -s checks
"""
import runpy
import subprocess
import sys
import unittest
from pathlib import Path

MAIN = Path(__file__).resolve().parents[1] / "today" / "main.py"


class TodayTests(unittest.TestCase):
    def result(self, *items):
        return runpy.run_path(str(MAIN))["today"](list(items))

    def test_mixed(self):
        self.assertEqual(self.result("T8:open:2", "T5:open:1", "T3:open:2", "T1:done:1"),
                         ["T5", "T8", "T3"])

    def test_swapped(self):
        self.assertEqual(self.result("T3:open:2", "T5:open:1", "T8:open:2"),
                         ["T5", "T3", "T8"])

    def test_empty(self):
        self.assertEqual(self.result(), [])

    def test_all_done(self):
        self.assertEqual(self.result("T3:done:1", "T4:done:2"), [])

    def test_cli(self):
        for args, output in [([], "EMPTY"), (["T3:done:2"], "EMPTY"),
                             (["T4:open:2", "T7:open:1"], "T7 T4")]:
            proc = subprocess.run([sys.executable, str(MAIN), *args], check=True,
                                  capture_output=True, text=True, timeout=5)
            self.assertEqual(proc.stdout, output + "\n")
