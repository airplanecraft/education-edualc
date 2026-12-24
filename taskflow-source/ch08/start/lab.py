"""Run a local lesson in its own folder.
Book: Chapter 5, section 5.1
Run: python lab.py test
"""
import sys
from pathlib import Path
import unittest


def main(args):
    if args == ["test"]:
        suite = unittest.defaultTestLoader.discover(".", "test_*.py")
        result = unittest.TextTestRunner(verbosity=2).run(suite)
        if result.skipped:
            print("Incomplete: one or more local tests were skipped.")
        return 0 if result.testsRun and result.wasSuccessful() and not result.skipped else 1
    if args == ["check-config"]:
        from edualc import gateway
        return 0 if gateway.check() else 1
    if args == ["check-start"]:
        if not Path("taskflow/search.py").is_file() or not Path("edualc").is_dir():
            raise SystemExit("Open the chapter folder first.")
        print("Ready: local Edualc and TaskFlow files.")
        return 0
    if len(args) == 2 and args[0] == "query":
        import json
        from taskflow.search import search
        data = Path("taskflow/tasks.json").read_text(encoding="utf-8")
        print(search(json.loads(data), args[1]))
        return 0
    if args == ["demo"]:
        from taskflow.main import demo
        demo()
        return 0
    raise SystemExit("Choose check-start, check-config, demo, or test.")


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
