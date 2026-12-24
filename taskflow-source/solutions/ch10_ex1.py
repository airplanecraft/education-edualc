"""Compare two target directories in fresh sessions.
Book: Chapter 10, section 10.1
Run: python solutions/ch10_ex1.py
"""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "ch10/end"))
from edualc.rules import handle


def main():
    for target in ("reports", "archive"):
        state = {"target": target}
        print(handle("List tasks.", state))
        print(handle("/inspect 1", state))


if __name__ == "__main__":
    main()
