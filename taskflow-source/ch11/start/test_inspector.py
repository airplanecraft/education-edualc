"""Run from ch05/end with python -m unittest test_inspector.
Book: Chapter 5, section 5.3
Run: python -m unittest discover
"""
import unittest
from edualc.inspector import Session


class InspectorTests(unittest.TestCase):
    def test_stop_discards_only_pending(self):
        s = Session()
        s.handle("Completed question")
        history = list(s.history)
        s.handle("/step")
        s.handle("Interrupted question")
        for _ in range(5):
            s.handle("/next")
        s.handle("/stop")
        self.assertEqual(s.history, history)
        self.assertEqual((s.reads, s.requests), (3, 3))
        self.assertIn("cancelled", s.handle("/status"))

    def test_invalid_argument(self):
        s = Session()
        s.handle("invalid")
        self.assertEqual(s.reads, 1)
        self.assertEqual(len([r for r in s.events if r[3]=="return"]), 2)
        self.assertEqual(s.requests, 2)

    def test_switch(self):
        s = Session()
        s.handle("Check")
        s.handle("/model alt")
        self.assertTrue(s.history)
        s.handle("/model replay")
        self.assertEqual(s.history, [])
        self.assertIn("answer", s.handle("Read the marker"))
