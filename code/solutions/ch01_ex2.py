"""Contrast a misleading pass with a counterexample.
Book: Chapter 1, section 1.4
Run: python solutions/ch01_ex2.py
"""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "ch01/start"))
from desk.line import next_ticket

cases = [(['A3', 'A5'], 'A3', 'A3'), (['A3', 'A20'], 'A3', 'A20')]
for tickets, rule, text in cases:
    called = next_ticket(tickets)
    print(f"{tickets}: rule={rule}, text={text}, called={called}")
    assert called == text
