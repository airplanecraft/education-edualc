"""Verify both recorded conversations without making a request."""
import json
from pathlib import Path

root = Path(__file__).resolve().parents[2] / "code/ch04/end/edualc"
for name in ("ask.json", "ask-alternate.json"):
    data = json.loads((root / name).read_text())
    first, second = data["turns"]
    history = second["request"]["messages"]
    assistant = first["response"]["choices"][0]["message"]
    assert history[:-2] == first["request"]["messages"]
    assert history[-2] == assistant
    assert history[-1]["tool_call_id"] == assistant["tool_calls"][0]["id"]
    marker, = [line.partition(":")[2].strip() for line in history[-1]["content"].splitlines()
               if line.startswith("# marker:")]
    answer = second["response"]["choices"][0]["message"]["content"]
    assert marker in answer and marker not in str(first["request"])
    assert data["outcome"] == ["answer", answer, 1]
    print(name, history[-1]["tool_call_id"], marker, answer)
