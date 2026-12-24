"""Follow the chapter's edits in a temporary copy of the untouched starter."""
import ast
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

code = Path(__file__).resolve().parents[2] / "code/ch02"
with tempfile.TemporaryDirectory() as tmp:
    folder = Path(tmp) / "start"
    shutil.copytree(code / "start", folder)
    target = folder / "edualc/chat.py"

    def replace(name, example):
        source = target.read_text()
        old = next(node for node in ast.parse(source).body if getattr(node, "name", None) == name)
        new = next(node for node in ast.parse(example).body if getattr(node, "name", None) == name)
        lines = source.splitlines(keepends=True)
        lines[old.lineno - 1:old.end_lineno] = [ast.get_source_segment(example, new) + "\n"]
        target.write_text("".join(lines))

    def run(command, stdin="", expected=""):
        result = subprocess.run([sys.executable, *command.split()], input=stdin, text=True,
                                cwd=folder, capture_output=True, check=True)
        assert expected in result.stdout, result.stdout

    run("lab.py check-start", expected="02")
    fixed = (code / "end/steps.py").read_text()
    complete = (code / "end/edualc/chat.py").read_text()
    for name in ("reply", "dialogue"):
        replace(name, fixed)
    run("-m edualc.chat", "Any question?\n", "I received your question.")
    replace("build_messages", complete)
    run("lab.py inspect", "A question\nThe follow-up\n", "Local example reply.")
    for name in ("make_payload", "read_reply", "reply"):
        replace(name, complete)
    replace("dialogue", fixed.replace("ask([question])", "ask(build_messages(question))"))
    first = "Why does A10 come before A2 when the tickets are sorted as text?\n"
    run("-m edualc.chat --replay", first, "Because text sorting")
    replace("dialogue", complete)
    run("-m edualc.chat --replay", first + "What if we compare the numbers on those same two tickets?\n",
        "If we compare the **numbers**")
    run("lab.py test", expected="PASS")
print("PASS: 2.1 fixed reply, 2.2 inspect, 2.3 one turn, 2.4 two turns, lab tests.")
