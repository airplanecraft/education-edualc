"""Check session isolation and local project preferences.
Book: Chapter 10, section 10.2
Run: python -m unittest test_rules
"""
import unittest
from edualc.rules import FILES, ROOT, handle, preferences


class RulesTest(unittest.TestCase):
    def test_two_sessions(self):
        for clear in (False, True):
            state = {}
            handle("Unique phrase.", state)
            if clear:
                handle("/clear", state)
            handle("List tasks.", state)
            users = [event["users"] for event in state["rule_events"]]
            self.assertEqual(users, [["Unique phrase."], ["List tasks."] if clear
                                     else ["Unique phrase.", "List tasks."]])

    def test_sources(self):
        self.assertEqual(preferences(ROOT, "reports", FILES)["format"], "count")
        self.assertEqual(preferences(ROOT, "reports", FILES[:1])["source"], "EDUALC.md")
        with self.assertRaises(ValueError):
            preferences(ROOT, "..", FILES)

    def test_pending(self):
        state = {"pending": True}
        handle("Keep this.", state)
        handle("/clear", state)
        self.assertEqual(len(state["history"]), 2)
