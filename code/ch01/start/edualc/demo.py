"""Show the desk and the local diagnostic.
Book: Chapter 1, section 1.1
Run: python lab.py test
"""
from pathlib import Path

from desk.line import next_ticket

ROOT = Path(__file__).resolve().parents[1]


def show_queue():
    tickets = (ROOT / "desk/tickets.txt").read_text(encoding="utf-8").splitlines()
    if not tickets or any(not ticket.startswith("A") or not ticket[1:].isdigit() for ticket in tickets):
        raise SystemExit("Enter one ticket such as A2 per line in desk/tickets.txt.")
    print("Tickets:", ", ".join(tickets))
    print("Called:", next_ticket(tickets))


def investigate():
    print("Offline stand-in requests: read desk/line.py")
    source = (ROOT / "desk/line.py").read_text(encoding="utf-8")
    print("Local reader returns:")
    print(source.rstrip())
    print("Offline stand-in: min compares the ticket strings. No file changed.")
