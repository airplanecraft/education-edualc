"""Check the chapter exercise.
Book: Chapter 4, section 4.1
Run: python lab.py test
"""
from unittest.mock import patch
from edualc.loop import run, scripted


def check():
    def always(messages, tools):
        return scripted([{"role":"system"}, {"role": "user"}], tools)

    with patch("pathlib.Path.read_text", side_effect=["A", "A"]) as read:
        assert run("?", always, limit=2, event=lambda x: None) == ("no-progress", None, 2)
        assert read.call_count == 2
    with patch("pathlib.Path.read_text", side_effect=["A", "B"]) as read:
        assert run("?", always, limit=2, event=lambda x: None) == ("budget", None, 2)
        assert read.call_count == 2
    with patch("pathlib.Path.read_text", side_effect=FileNotFoundError):
        assert run("marker", scripted, event=lambda x: None)[1:] == ("Insufficient evidence.", 0)
    with patch("pathlib.Path.read_text") as read:
        assert run("?", lambda m,t: {"content":"A10"}) == ("unverified", "A10", 0)
        read.assert_not_called()
    def invalid(messages, tools):
        return {"tool_calls": [{"function": {}}]}

    with patch("pathlib.Path.read_text") as read:
        assert run("?", invalid)[0::2] == ("invalid-call", 0)
        assert run("?", scripted, limit=0) == ("budget", None, 0)
        read.assert_not_called()
    with patch("pathlib.Path.read_text", return_value="Error: sample"):
        outcome = run("?", scripted, confirm=lambda _: False, event=lambda _: None)
        assert outcome == ("withheld", None, 1)
    print("PASS: repeated result, changed result, missing file, unverified answer.")
