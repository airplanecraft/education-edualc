"""Check each published output against a clean, trusted companion checkout."""
from pathlib import Path
import json
import os
import re
import shlex
import shutil
import subprocess
import sys
import tempfile

book = Path(__file__).resolve().parents[1]
repo = Path(sys.argv[1]).resolve()
assert (repo / "ch14/end/handoff.py").is_file()
verified = 0
for path in sorted((book / "chapters").glob("*/traces/*.json")):
    chapter = path.parents[1] / "en/chapter.md"
    if "trace=" + path.name not in chapter.read_text():
        continue
    trace = json.loads(path.read_text())
    entry = trace["entry"]
    source = (repo / entry).read_text()
    assert source == next(s["text"] for s in trace["steps"] if s["kind"] == "code"), path
    expected = next(s["text"] for s in trace["steps"] if s["kind"] == "stdout")
    args = trace["command"]
    if len(args) == 1:
        args = shlex.split(args[0])
    if args[0] == "python":
        args = args[1:]
    assert "--live" not in args and expected.strip()
    with tempfile.TemporaryDirectory() as tmp:
        if entry.startswith("solutions/"):
            cwd = repo
        else:
            cwd = Path(tmp) / "end"
            shutil.copytree(repo / entry.split("/")[0] / "end", cwd)
        run = subprocess.run(
            [sys.executable, "-B", *args], cwd=cwd, input=trace.get("stdin", ""),
            text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=30,
            env=dict(PATH=os.environ["PATH"], HOME=tmp, PYTHONDONTWRITEBYTECODE="1", OFFLINE="1"),
        )
    def normalize(text):
        return re.sub(r"Ran 4 tests in [0-9.]+s", "Ran 4 tests", text)
    assert normalize(expected.strip()) in normalize(run.stdout), path
    print(path.parent.parent.name, path.name, entry, run.returncode)
    verified += 1
assert verified == 31
