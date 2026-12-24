"""Identify successful reads by their call ID.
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
    session.handle("invalid second argument")
    return [identifier for _, _, _, kind, identifier, detail in session.events
            if kind == "execute" and detail == "read"]


if __name__ == "__main__":
    import os
    os.chdir(CHAPTER)
    print(exercise())
