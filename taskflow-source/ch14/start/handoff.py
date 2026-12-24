"""Pass selected TaskFlow records into the delivered component.
Book: Chapter 14, section 14.4
Run: python handoff.py
"""
import runpy
from pathlib import Path

RECORDS = [("T8", "open", 2), ("T5", "open", 1),
           ("T3", "open", 2), ("T1", "done", 1)]


def deliver(records):
    component = Path(__file__).parent / "today" / "main.py"
    today = runpy.run_path(str(component))["today"]
    return today([f"{identifier}:{state}:{priority}"
                  for identifier, state, priority in records])


if __name__ == "__main__":
    print(" ".join(deliver(RECORDS)) or "EMPTY")
