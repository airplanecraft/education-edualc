"""Verify independent snapshots and the local budget.
Book: Chapter 11, section 11.1
Run: python -m unittest test_context
"""
import unittest
from edualc.context import handle, snapshot


class Context(unittest.TestCase):
    def test_copy(self):
        block = {"text": "first", "private": "secret"}
        old = snapshot([{"content": [block]}])
        block["text"] = "second"
        self.assertIn("first", str(old))
        self.assertNotIn("secret", str(old))
        self.assertIn("[omitted]", str(old))

    def test_requests(self):
        state = {}
        handle("Review convention", state)
        self.assertEqual(handle("Review failure", state), "FAIL case-17")
        self.assertEqual(state["context_events"][0]["included"], ["convention"])
        self.assertEqual(state["context_events"][1]["included"], ["log"])
        state["context_limit"] = 40
        self.assertEqual(handle("Review failure", state), "Narrow the task.")
        self.assertEqual(len(state["context_events"]), 2)

    def test_reread(self):
        from pathlib import Path
        from tempfile import TemporaryDirectory
        from unittest.mock import patch

        with TemporaryDirectory() as folder:
            source = Path(folder) / "context_log.txt"
            with patch("edualc.context.SOURCE", source):
                state = {}
                handle("/context compact", state)
                for case in ("case-17", "case-23"):
                    source.write_text(f"FAIL {case}\n", encoding="utf-8")
                    self.assertIn(case, handle("Review failure", state))
                first, second = state["context_events"]
                self.assertIn("case-17", str(first))
                self.assertNotIn("case-23", str(first))
                self.assertIn("case-23", str(second))
