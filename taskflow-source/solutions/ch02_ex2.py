"""Distinguish a replay mismatch from an error in an API response.
Book: Chapter 2, section 2.1
Run: python solutions/ch02_ex2.py
"""
from pathlib import Path
import subprocess
import sys

end = Path(__file__).resolve().parents[1] / "ch02" / "end"
sys.path.insert(0, str(end))
from edualc.chat import read_reply

trial = subprocess.run([sys.executable, "-m", "edualc.chat", "--replay"],
                       cwd=end, input="A different question\n", text=True, capture_output=True)
assert trial.returncode == 1 and trial.stderr.strip() == "Recording mismatch. No request sent.", trial
print(trial.stderr.strip(), file=sys.stderr)
try:
    read_reply({"error": {"message": "request denied (teaching fixture)"}})
except ValueError as error:
    assert str(error) == "request denied (teaching fixture)"
    print(error)
else:
    raise AssertionError("The error response was accepted.")
