"""Keep the last failing case while compacting the log.
Book: Chapter 11, section 11.1
Run: python solutions/ch11_ex1.py
"""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "ch11/end"))
from edualc.context import handle

state = {}
for line in ("Review failure", "/context compact", "Review failure", "/context diff"):
    print(handle(line, state))
