"""Inspect the TaskFlow search bug.
Book: Chapter 1, section 1.2
Run: python lab.py demo
"""
import argparse
from edualc.demo import ROOT, show_tasks
from taskflow.search import search

parser = argparse.ArgumentParser()
parser.add_argument("command", choices=["check-start", "demo", "test"])
parser.add_argument("query", nargs="?", default="login")
args = parser.parse_args()
if args.command == "demo":
    show_tasks(args.query)
elif args.command == "check-start":
    for name in ("taskflow/search.py", "taskflow/tasks.json", "edualc/demo.py"):
        if not (ROOT / name).is_file():
            raise SystemExit(f"Missing: {name}")
    print("Ready: TaskFlow search and sample tasks.")
else:
    tasks = [{"id": "T9", "title": "Login", "status": "open"},
             {"id": "T1", "title": "Login", "status": "done"}]
    assert search(tasks, "login") == ["T9", "T1"]
    assert search(tasks, "export") == []
    print("PASS: reproduced the known bug. No repair attempted.")
