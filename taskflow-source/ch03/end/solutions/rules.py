"""Check the chapter exercise.
Book: Chapter 3, section 3.1
Run: python lab.py test
"""
from pathlib import Path
from edualc.tools import TOOLS

FILES = {"line": Path("taskflow/search.py"), "rules": Path("taskflow/rules.txt")}
TOOLS[0]["function"]["parameters"]["properties"]["key"]["enum"] = list(FILES)


def read_line(key):
    if not isinstance(key, str) or key not in FILES:
        return "Error: unknown file key."
    try:
        return FILES[key].read_text(encoding="utf-8")
    except FileNotFoundError:
        return "Error: registered file is missing."
