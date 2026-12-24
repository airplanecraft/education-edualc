"""Check edits in disposable workspaces.
Book: Chapter 8, section 8.4
Run: python -B -m unittest test_edit
"""
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from edualc.edit import Editor


class Edits(unittest.TestCase):
    def setUp(self):
        folder = TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.editor = Editor(folder.name, "report.py", create_only=True)
        self.path = Path(folder.name, "report.py")

    def test_create_and_update(self):
        e = self.editor
        e.preview("create", "", "one")
        self.assertFalse(self.path.exists())
        e.apply()
        for operation in ("create", "update"):
            with self.assertRaises(ValueError):
                e.preview(operation, "one", "two")
        e.enable_updates()
        e.preview("update", "one", "two")
        e.apply()
        self.assertEqual(self.path.read_text(), "two")
        e.preview_undo()
        self.assertEqual(self.path.read_text(), "two")
        e.apply()
        self.assertEqual(self.path.read_text(), "one")

    def test_conflicts_and_ambiguous_matches(self):
        self.editor.enable_updates()
        self.path.write_text("aaa")
        for old in ("aa", "x", ""):
            with self.assertRaises(ValueError):
                self.editor.preview("update", old, "new")
        self.editor.preview("update", "aaa", "new")
        self.path.write_text("mine")
        with self.assertRaises(ValueError):
            self.editor.apply()
        self.assertEqual(self.path.read_text(), "mine")

    def test_stale_undo(self):
        e = self.editor
        self.path.write_text("one")
        e.enable_updates()
        e.preview("update", "one", "two")
        e.apply()
        self.path.write_text("my change")
        with self.assertRaises(ValueError):
            e.preview_undo()
        self.assertEqual(self.path.read_text(), "my change")
