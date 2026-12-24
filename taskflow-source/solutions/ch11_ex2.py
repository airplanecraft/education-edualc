"""Reserve the complete call and receipt before packing history.
Book: Chapter 11, section 11.1
Run: python solutions/ch11_ex2.py
"""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "ch11/end"))
from edualc.context import chars, msg, pack

call = {"role": "assistant", "tool_calls": [{"id": "read-7"}]}
receipt = {"role": "tool", "tool_call_id": "read-7", "content": "FAIL case-17"}
required = [msg("system", "Report evidence."), call, receipt, msg("user", "Review failure")]
for limit in (chars(required) + 60, chars(required) + 59):
    try:
        messages, _ = pack(required, [], limit, 60)
        print(messages[1]["tool_calls"][0]["id"], messages[2]["tool_call_id"])
    except ValueError as error:
        print(error)
