"""Check source search behavior.
Book: Chapter 6, section 6.3
Run: python -m unittest discover
"""
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from edualc.search import hits, read


class SourceSearchTests(unittest.TestCase):
    def test_search_lists_all_kinds(self):
        root = Path(__file__).parent / "taskflow"
        self.assertEqual([name for name, _ in hits(root, "lower")],
                         ["legacy/search.py", "notes.txt", "search.py"])

    def test_refuse_parent(self):
        with self.assertRaises(ValueError):
            read(Path("."), "../notes.txt")

    def test_linked_component(self):
        with TemporaryDirectory() as folder:
            root = Path(folder)
            (root / "ordinary").mkdir()
            try:
                (root / "legacy").symlink_to(root / "ordinary", target_is_directory=True)
            except OSError:
                self.skipTest("directory symlink unavailable")
            with self.assertRaisesRegex(ValueError, "linked path"):
                read(root, "legacy/search.py")
