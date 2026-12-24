"""Display the inputs and the result before diagnosing search.
Book: Chapter 1, section 1.3
Run: python -m edualc demo
"""
import json
from pathlib import Path
from taskflow.search import search

ROOT = Path(__file__).resolve().parents[1]


def show_tasks(query):
    try:
        tasks = json.loads((ROOT / "taskflow/tasks.json").read_text(encoding="utf-8"))
        if not isinstance(tasks, list):
            raise ValueError
        for task in tasks:
            if task["status"] not in ("open", "done"):
                raise ValueError
            print(task["id"], task["status"], task["title"])
        print("Query:", query)
        print("Matches:", *search(tasks, query))
    except (ValueError, KeyError, TypeError, AttributeError):
        raise SystemExit("Check IDs, titles, status and JSON syntax in taskflow/tasks.json.")


def investigate():
    print("Offline stand-in requests: read taskflow/search.py")
    source = (ROOT / "taskflow/search.py").read_text(encoding="utf-8")
    print("Local reader returns:")
    print(source.rstrip())
    if 'if query.lower() in task["title"].lower():' in source and 'task["status"]' not in source:
        print("Script: title checked, status missing. No file changed.")
    else:
        print("Script: unfamiliar source. Check it manually.")
