"""Record offline probe stdout using the saved live assistant response."""
from datetime import datetime, timezone
import json
from pathlib import Path
import platform
import subprocess
import sys

root = Path(__file__).resolve().parents[2]
stage = root / "code/ch03/end"
cmd = [sys.executable, "-B", "-m", "edualc", "probe", "--replay"]
result = subprocess.run(cmd, cwd=stage, check=True, capture_output=True, text=True)
turn = json.loads((stage / "edualc/probe.json").read_text())
trace = dict(version=1, lesson="03-tools", recordedAt=datetime.now(timezone.utc).isoformat(),
             framework="Python", frameworkVersion=platform.python_version(),
             model=turn["request"]["model"], command=cmd[2:], entry="ch03/end/edualc/__main__.py",
             steps=[dict(kind="stdout", text=result.stdout)])
(root / "chapters/03-tools/traces/probe.json").write_text(json.dumps(trace, indent=2) + "\n")
