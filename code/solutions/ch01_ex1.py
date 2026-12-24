"""Find a pair where the desk calls the wrong ticket.
Book: Chapter 1, section 1.4
Run: python solutions/ch01_ex1.py
"""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "ch01/start"))
from desk.line import next_ticket

cases = [(['A4', 'A21'], 'A4', 'A21')]
for tickets, rule, text in cases:
    called = next_ticket(tickets)
    print(f"{tickets}: rule={rule}, text={text}, called={called}")
    assert called == text
