"""Regenerate chapter traces offline from the book's actual model recording."""
import json
import platform
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

book = Path(__file__).resolve().parents[2]
end = book / "code/ch02/end"
turns = json.loads((end / "edualc/recording.json").read_text())["turns"]
questions = [t["request"]["messages"][-1]["content"] for t in turns]
run = subprocess.run([sys.executable, "-m", "edualc.chat", "--replay"], cwd=end,
                     input="\n".join(questions) + "\n", text=True, capture_output=True, check=True)
actual = run.stdout
cards = []
trace = dict(version=1, lesson="02-chat", recordedAt=datetime.fromtimestamp(
    turns[0]["response"]["created"], timezone.utc).isoformat(), framework="Python",
    frameworkVersion=platform.python_version(), model=turns[0]["response"]["model"],
    command=["python -m edualc.chat --replay"], entry="ch02/end/edualc/chat.py")
for i, turn in enumerate(turns, 1):
    response = turn["response"]
    usage = response["usage"]
    report = (f"Model: {response['model']}\nInput: {usage['prompt_tokens']}  "
              f"Output: {usage['completion_tokens']}  Total: {usage['total_tokens']}\n"
              + response["choices"][0]["message"]["content"])
    prompt = "First question: " if i == 1 else "Follow-up: "
    prefix = prompt + "Recorded request: " + json.dumps(turn["request"], ensure_ascii=False) + "\n"
    expected = prefix + report + "\n"
    assert actual.startswith(expected), f"Turn {i} differs from the recorded request, usage, or reply."
    cards.append(actual[len(prefix):len(expected)-1])
    actual = actual[len(expected):]
assert actual == "", "Unexpected trailing output"
for i, card in enumerate(cards, 1):
    trace["steps"] = [{"kind": "stdout", "text": card}]
    (book / f"chapters/02-chat/traces/turn-{i}.json").write_text(
        json.dumps(trace, ensure_ascii=False, indent=2) + "\n")
print(trace["recordedAt"], "Both recorded responses reproduced.")
