"""Reproduce the bug twice in an isolated copy of TaskFlow.
Book: Chapter 1, section 1.3
Run: python solutions/ch01_ex1.py
"""
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

SOURCE = Path(__file__).resolve().parents[1] / "ch01/start"


def compare(rows, query, changed_index, expected, actual):
    with tempfile.TemporaryDirectory() as folder:
        work = Path(folder) / "start"
        shutil.copytree(SOURCE, work, ignore=shutil.ignore_patterns(".env", ".edualc", "__pycache__"))
        path = work / "taskflow/tasks.json"
        original = path.read_bytes()
        tasks = json.loads(original) if rows is None else [dict(row) for row in rows]
        for run, prediction in enumerate((expected, "EMPTY")):
            if run:
                tasks[changed_index]["status"] = "done"
            print("Expected:", prediction)
            path.write_text(json.dumps(tasks), encoding="utf-8")
            output = subprocess.check_output(
                [sys.executable, "-B", "lab.py", "demo", query], cwd=work, text=True)
            print(output, end="")
            assert output.splitlines()[-1] == "Matches: " + actual
        assert original == (SOURCE / "taskflow/tasks.json").read_bytes()
        print("PASS: done tasks still match by title. Original file unchanged.")


if __name__ == "__main__":
    rows = [{"id": "T8", "title": "Print receipt", "status": "done"},
            {"id": "T4", "title": "Print label", "status": "open"}]
    compare(rows, "print", 1, "T4", "T8 T4")
