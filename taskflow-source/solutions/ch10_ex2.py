"""Evaluate a quantity-only answer against required identifiers.
Book: Chapter 10, section 10.1
Run: python solutions/ch10_ex2.py
"""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "ch10/end"))
from edualc.rules import handle


def main():
    state = {"target": "reports"}
    answer = handle("List tasks.", state)
    print("Answer:", answer)
    expected = ["TASK-104", "TASK-217"]
    print("Deliver:", answer.split(", ") == expected)


if __name__ == "__main__":
    main()
