"""Run in ch04/end: python ../../solutions/ch04_ex2.py
Book: Chapter 4, section 4.1
Run: python solutions/ch04_ex2.py
"""
from pathlib import Path
import sys
import os
chapter = Path(__file__).resolve().parents[1] / "ch04/end"
os.chdir(chapter)
sys.path.insert(0, str(chapter))
from edualc.loop import scripted
from edualc.chat import build_messages
from edualc.tools import TOOLS, dispatch
history = build_messages("Read the marker in line")
first = scripted(history, TOOLS)
history.append(first)
receipt, = dispatch(first["tool_calls"])
receipt["tool_call_id"] = "wrong"
history.append(receipt)
try:
    scripted(history, TOOLS)
except ValueError as error:
    assert str(error) == "Missing matching receipt."
    print(error)
else:
    raise AssertionError("Expected the mismatched receipt to be rejected.")
