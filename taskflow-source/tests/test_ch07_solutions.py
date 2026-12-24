"""Exercise the two approval examples.
Book: Chapter 7, section 7.3
Run: python -m unittest discover -s tests -p test_ch07_solutions.py
"""
import sys
from pathlib import Path
import unittest
from dataclasses import replace

ROOT = Path(__file__).resolve().parents[1]
from importlib.util import spec_from_file_location, module_from_spec


def load(name, path):
    spec = spec_from_file_location(name, ROOT / path)
    module = module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


policy = load("policy07", "ch07/end/edualc/policy.py")
unattended = load("ex71", "solutions/ch07_ex1.py").unattended
approve_exact = load("ex72", "solutions/ch07_ex2.py").approve_exact


class Exercises(unittest.TestCase):
    def test_unattended(self):
        p = policy.Proposal("update", "search.py", "A", "B")
        self.assertEqual(unattended(policy.Policy(), p), ("ask", []))

    def test_changed_fields(self):
        p = policy.Proposal("update", "search.py", "A", "B")
        for field in ("operation", "target", "old", "new"):
            self.assertFalse(approve_exact(p)(replace(p, **{field: "changed"})))
        self.assertTrue(approve_exact(p)(p))
