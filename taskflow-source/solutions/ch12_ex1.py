"""Pair shuffled receipts by identity before encoding them.
Book: Chapter 12, section 12.1
Run: python solutions/ch12_ex1.py
"""


import os
import sys
from pathlib import Path

END = Path(__file__).resolve().parents[1] / "ch12/end"
sys.path.insert(0, str(END))
from edualc.protocols import encode_deep, encode_other
from edualc.tools import TOOLS, dispatch


def ordered(calls, receipts):
    ids = [call["id"] for call in calls]
    index = {r["tool_call_id"]: r for r in receipts}
    if (not all(ids) or len(set(ids)) != len(ids) or
            set(ids) != set(index) or len(index) != len(receipts)):
        raise ValueError("Missing, duplicate, or unexpected receipt.")
    return [index[key] for key in ids]


def compare():
    calls = [dict(id=key, type="function", function=dict(
        name="read_line", arguments='{"key":"line"}')) for key in ("a", "b")]
    reads = []

    def count():
        reads.append(1)

    receipts = dispatch(calls, count)
    history = [dict(role="user", content="Read twice."),
               dict(role="assistant", tool_calls=calls)]
    history.extend(ordered(calls, receipts[::-1]))
    deep = encode_deep("sample", history, TOOLS)["messages"]
    other = encode_other("sample", history, TOOLS)["messages"]
    return ([r["tool_call_id"] for r in deep[-2:]],
            [r["tool_use_id"] for r in other[-1]["content"]], len(reads))


if __name__ == "__main__":
    os.chdir(END)
    print(compare())
