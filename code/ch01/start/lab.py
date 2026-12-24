"""Check this exercise from the chapter directory.
Book: Chapter 1, section 1.2
Run: python lab.py test
"""
import argparse
from edualc.demo import ROOT, show_queue
from desk.line import next_ticket

parser = argparse.ArgumentParser()
parser.add_argument("command", choices=["check-start", "demo", "test"])
command = parser.parse_args().command
if command == "demo":
    show_queue()
elif command == "check-start":
    for name in ("desk/line.py", "desk/tickets.txt", "edualc/demo.py"):
        if not (ROOT / name).is_file():
            raise SystemExit(f"Missing: {name}")
    print("Chapter 01 files present.")
else:
    assert next_ticket(["A1", "A2"]) == "A1"
    assert next_ticket(["A2", "A10"]) == "A10"
    print("Two observations confirmed, including the known wrong call.")
