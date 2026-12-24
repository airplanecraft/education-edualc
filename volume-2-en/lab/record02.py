"""Collect the Chapter 2 offline teaching replay with the exact source used."""
from datetime import datetime, timezone
import json
import os
from pathlib import Path
import platform
import subprocess
import sys

book = Path(__file__).resolve().parents[1]
entry = Path("ch02/start/lab.py")
script = book / "code" / entry
args = ["lab.py", "replay"]
source = script.read_text()
result = subprocess.run([sys.executable, *args], cwd=script.parent, text=True,
                        env=dict(os.environ, OFFLINE="1"), capture_output=True, check=True)
if script.read_text() != source:
    raise RuntimeError("Source changed during recording")
trace = dict(version=1, lesson="02-config", recordedAt=datetime.now(timezone.utc).isoformat(),
             model="none", framework="Python", frameworkVersion=platform.python_version(),
             command=["python", *args], env={"OFFLINE": "1"}, entry=str(entry),
             steps=[dict(kind="code", text=source), dict(kind="stdout", text=result.stdout)])
(book / "chapters/02-config/traces/replay.json").write_text(json.dumps(trace, indent=2) + "\n")
