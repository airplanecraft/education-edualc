"""Exercise the evidence gate on isolated copies.
Book: Chapter 9, section 9.3
Run: python -B -m unittest test_runner
"""
import os
from pathlib import Path
import py_compile
import shutil
from tempfile import TemporaryDirectory
import unittest

from edualc.runner import allowed, handle, verify

ROOT = Path(__file__).resolve().parent
REQUIRED = ["test_search.SearchTests.test_" + name for name in
            ("open_export", "no_match", "hide_done_login", "keep_input_order")]


class VerificationTests(unittest.TestCase):
    def setUp(self):
        folder = TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name) / "exercise"
        shutil.copytree(ROOT / "fixed", self.root, ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
        self.test = self.root / "checks/test_search.py"

    def test_fixed_then_old(self):
        self.assertTrue(verify(self.root, REQUIRED)["ok"])
        shutil.copyfile(ROOT / "old/taskflow/search.py", self.root / "taskflow/search.py")
        self.assertEqual(len(verify(self.root, REQUIRED)["failed"]), 2)

    def test_stale(self):
        state = dict(root=self.root, required=REQUIRED)
        handle("/verify", state)
        handle("/approve-tests", state)
        old = state["report"]
        handle("/verify", state)
        handle("/approve-tests", state)
        state["report"] = old
        self.assertTrue(handle("/evidence", state).startswith("HOLD"))
        self.test.write_text(self.test.read_text() + "\n")
        self.assertFalse(allowed(self.root, REQUIRED, old, old["run_id"]))

    def test_incomplete_report_and_empty_requirements(self):
        r = verify(self.root, REQUIRED)
        self.assertFalse(allowed(self.root, [], r, r["run_id"]))
        for key in ("passed", "failed", "count", "clean", "status", "code", "run_id", "version"):
            with self.subTest(key=key):
                incomplete = r.copy()
                del incomplete[key]
                self.assertFalse(allowed(self.root, REQUIRED, incomplete, r["run_id"]))

    def test_skip_and_empty(self):
        self.test.write_text(self.test.read_text().replace("    def test_hide",
                             '    @unittest.skip("later")\n    def test_hide'))
        r = verify(self.root, REQUIRED)
        self.assertEqual((r["count"], r["code"], r["ok"]), (4, 0, False))
        self.test.unlink()
        self.assertFalse(verify(self.root, REQUIRED)["ok"])

    def test_bounds(self):
        self.test.write_text("import time\ntime.sleep(10)")
        self.assertEqual(verify(self.root, REQUIRED, timeout=.5)["status"], "timeout")
        self.test.write_text("print('x' * 100000)")
        self.assertEqual(verify(self.root, REQUIRED, limit=100)["status"], "output limit")

    def test_same_size_and_timestamp(self):
        path = self.root / "taskflow/search.py"
        py_compile.compile(str(path), doraise=True)
        stamp = path.stat()
        path.write_bytes(path.read_bytes().replace(b'== "open"', b'!= "open"'))
        os.utime(path, ns=(stamp.st_atime_ns, stamp.st_mtime_ns))
        self.assertFalse(verify(self.root, REQUIRED)["ok"])
