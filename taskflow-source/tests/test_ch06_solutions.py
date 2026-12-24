"""Check source search behavior.
Book: Chapter 6, section 6.3
Run: python -m unittest discover
"""
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from solutions.ch06_ex1 import candidates
from solutions.ch06_ex2 import executed_candidate


class SearchExercises(unittest.TestCase):
    def test_identical_candidates(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            (root / "sample").mkdir()
            paths = [root / "sample" / name for name in ("notes.txt", "search.py")]
            for path in paths:
                path.write_text("lower", encoding="utf8")
            self.assertEqual(len(candidates(root)), 2)
            self.assertEqual(executed_candidate(paths, SimpleNamespace(__file__=paths[1])), paths[1])

    def test_scripts(self):
        import subprocess
        import sys
        root = Path(__file__).resolve().parents[1]
        for file in ("solutions/ch06_ex1.py", "solutions/ch06_ex2.py"):
            result = subprocess.check_output([sys.executable, file], cwd=root, text=True)
            self.assertIn("search.py", result)
