"""Record reviewed TaskFlow verification examples.
Book: Chapter 9, section 9.1
Run: python -B probe_tests.py old
"""
from pathlib import Path
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest

from edualc.runner import verify
from test_runner import REQUIRED

ROOT = Path(__file__).resolve().parent


def probe(mode):
    with TemporaryDirectory() as name:
        root = Path(name)
        source = ROOT / ("old" if mode == "old" else "fixed")
        for file in ("checks/test_search.py", "taskflow/search.py", "taskflow/tasks.json"):
            target = root / file
            target.parent.mkdir(exist_ok=True)
            shutil.copyfile(source / file, target)
        test = root / "checks/test_search.py"
        if mode == "count":
            path = root / "taskflow/search.py"
            path.write_text(path.read_text().replace("return matches", "return len(matches)"))
        if mode == "skip":
            test.write_text('import unittest\nclass Only(unittest.TestCase):\n'
                            '    @unittest.skip("pending")\n    def test_required(self): pass\n')
        if mode == "empty":
            test.unlink()
            py = [sys.executable, "-B", "-X", "pycache_prefix=" + str(root.parent / (root.name + "-empty"))]
            print("discover exit:", subprocess.run(py + ["-m", "unittest", "discover", "-s", "checks"],
                  cwd=root, capture_output=True).returncode)
            print("wrapper exit:", subprocess.run(py + ["-c", "import unittest as u; "
                  "u.TextTestRunner().run(u.TestSuite())"], cwd=root, capture_output=True).returncode)
        if mode == "timeout":
            test.write_text("import time\ntime.sleep(20)\n")
        required = ["test_search.Only.test_required"] if mode == "skip" else REQUIRED
        report = verify(root, required, timeout=.5 if mode == "timeout" else 5)
        print("status:", report["status"], "exit:", report["code"], "ran:", report["count"])
        print("passed:", ", ".join(sorted(report["passed"])) or "(none)")
        print("missing:", ", ".join(sorted(set(required) - set(report["passed"]))) or "(none)")
        print("decision:", "PASS" if report["ok"] else "HOLD")


if __name__ == "__main__":
    probe(sys.argv[1])
