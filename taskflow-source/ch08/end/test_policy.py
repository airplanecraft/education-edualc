"""Test local dispatch decisions.
Book: Chapter 7, section 7.2
Run: python -m unittest test_policy
"""
import unittest
from dataclasses import replace
from edualc.policy import Policy, Proposal, learn_command


class PermissionTest(unittest.TestCase):
    def test_dispatch(self):
        p = Proposal("update", "search.py", "a", "b")
        calls = []
        for mode, target, answer, expected in [
            ("plan", "search.py", True, "deny"), ("review", "tasks.json", True, "deny"),
            ("review", "search.py", False, "deny"), ("review", "search.py", True, "allow")
        ]:
            self.assertEqual(Policy(mode=mode).run(replace(p, target=target), calls.append,
                                                   approve=lambda _: answer), expected)
        self.assertEqual(calls, [p])
        self.assertEqual(Policy().run(p, calls.append), "ask")
        self.assertEqual(calls, [p])

    def test_text(self):
        state = {}
        self.assertIsNone(learn_command("allow tasks.json", state))
        learn_command("/step", state)
        self.assertIn("writes=0", learn_command("/next", state))
