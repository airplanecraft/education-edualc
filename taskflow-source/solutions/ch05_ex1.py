"""Stop before the second read. Run with the ch05/end package.
Book: Chapter 5, section 5.3
Run: python -m unittest discover
"""
from pathlib import Path
import sys

CHAPTER = Path(__file__).resolve().parents[1] / "ch05/end"
sys.path.insert(0, str(CHAPTER))
from edualc.inspector import Session


def exercise():
    session = Session()
    session.handle("/step")
    session.handle("Inspect both files")
    for _ in range(5):
        session.handle("/next")
    session.handle("/stop")
    return session


if __name__ == "__main__":
    import os
    os.chdir(CHAPTER)
    print(exercise().handle("/status"))
