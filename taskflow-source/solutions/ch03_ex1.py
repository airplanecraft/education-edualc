"""From ch03/end: python ../../solutions/ch03_ex1.py
Book: Chapter 3, section 3.1
Run: python solutions/ch03_ex1.py
"""
from pathlib import Path
import sys
from unittest.mock import patch

import os
chapter = Path(__file__).resolve().parents[1] / "ch03/end"
os.chdir(chapter)
sys.path.insert(0, str(chapter))
from edualc import tools

FILES = {"line": Path("taskflow/search.py"), "rules": Path("taskflow/rules.txt")}


def read_registered(key):
    if not isinstance(key, str) or key not in FILES:
        return "Error: unknown file key."
    try:
        return FILES[key].read_text(encoding="utf-8")
    except FileNotFoundError:
        return "Error: registered file is missing."


def request(identifier, arguments):
    return {"id": identifier, "type": "function",
            "function": {"name": "read_line", "arguments": arguments}}


def install():
    tools.TOOLS[0]["function"]["parameters"]["properties"]["key"]["enum"] = list(FILES)
    tools.read_line = read_registered


if __name__ == "__main__":
    install()
    result = tools.dispatch([request("rules-example", '{"key":"rules"}')])[0]
    assert result["content"] == FILES["rules"].read_text(encoding="utf-8")
    with patch("pathlib.Path.read_text") as read:
        error = tools.dispatch([request("no-key", "{}")])[0]
        assert error["tool_call_id"] == "no-key" and error["content"].startswith("Error:")
        read.assert_not_called()
    print(result["content"], end="")
