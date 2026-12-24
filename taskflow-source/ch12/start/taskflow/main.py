"""Run TaskFlow's local search example.
Book: Chapter 6, section 6.1
Run: python lab.py demo
"""
import json
from pathlib import Path

from . import search


def demo():
    tasks = json.loads(Path(__file__).with_name("tasks.json")
                       .read_text(encoding="utf8"))
    ids = search.search(tasks, "login")
    print("called |", Path(search.__file__).relative_to(
        Path(__file__).parent.parent))
    print("matches |", ", ".join(ids))
