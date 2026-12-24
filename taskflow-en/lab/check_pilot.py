"""Rebuild exercises from listing regions in an offline copy of the companion repo."""
from pathlib import Path
import json, os, re, shutil, subprocess, sys, tempfile

book = Path(__file__).resolve().parents[1]
repo = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else book / "code"
env = dict(os.environ, OFFLINE="1", PYTHONDONTWRITEBYTECODE="1")
parts = {}
for chapter in sorted((book / "chapters").glob("0[1-4]-*")):
    text = (chapter / "en/chapter.md").read_text()
    for num, path, label in re.findall(r"listing id=([\d.]+) file=(\S+) region=(\S+)", text):
        src = (repo / path).read_text()
        parts[num] = src.split("# region: " + label + "\n")[1].split("# endregion")[0].rstrip()
assert len(parts) == 17

with tempfile.TemporaryDirectory() as tmp:
    for n in range(1, 5):
        stage = Path(tmp) / f"ch{n:02}"
        shutil.copytree(repo / stage.name / "start", stage,
                        ignore=shutil.ignore_patterns(".env", ".edualc", "__pycache__"))
        def run(*args, data="", fail=False):
            r = subprocess.run([sys.executable, "-B", *args], cwd=stage, env=env,
                               input=data, capture_output=True, text=True, timeout=10)
            assert (r.returncode != 0) == fail, (args, r.stdout, r.stderr)
            return r.stdout + r.stderr

        run("lab.py", "check-start")
        src = stage / "edualc"
        if n == 1:
            tasks = stage / "taskflow/tasks.json"
            assert "Matches: T1 T2" in run("lab.py", "demo")
            tasks.write_text(tasks.read_text().replace('"open"', '"done"'))
            assert "T2 done" in run("lab.py", "demo")
            assert "Matches: T1 T2" in run("lab.py", "demo")
        if n == 2:
            path = src / "chat.py"
            old = path.read_text()
            path.write_text(old.split("def build_messages")[0] +
                            "\n\n".join(parts[f"2.{i}"] for i in range(2, 7)) +
                            "\n\nif __name__" + old.split("if __name__")[1])
            turns = json.loads((src / "recording.json").read_text())["turns"]
            questions = [t["request"]["messages"][-1]["content"] for t in turns]
            replay = ("-m", "edualc.chat", "--replay")
            both = "\n".join(questions) + "\n"
            for line, follow in [("Is T3 open?", False), (questions[0] + "\nWhy?", True)]:
                out = run(*replay, data=line+"\n", fail=True)
                assert "Recording mismatch" in out and ("Follow-up:" in out) == follow
        if n == 3:
            path = src / "chat.py"
            path.write_text(path.read_text().split("def make_payload")[0] +
                            "\n\n".join(parts[f"3.{i}"] for i in range(3, 7)) + "\n")
            with (src / "tools.py").open("a") as f:
                for i in (2, 1, 7, 8):
                    f.write("\n" + parts[f"3.{i}"] + "\n")
            assert 'tool_call_id' in run("-m", "edualc", "probe", "--replay")
        if n == 4:
            (src / "loop.py").write_text("\n\n".join(parts[i] for i in ["4.2","4.3","4.1"])+"\n")
            for marker in ["amber-kite-47", "fresh-local-12"]:
                line = stage / "taskflow/search.py"
                line.write_text(line.read_text().replace("amber-kite-47", marker))
                assert run("-m", "edualc", "ask", "Read the marker in line").strip().endswith(
                    f"answer | {marker} | 1")
            assert "('withheld', None, 1)" in run("-c", "from edualc.loop import run,scripted; print(run('?', scripted, confirm=lambda _:False))")
        if n > 1:
            assert run(*replay, data=both).count("Input:") == 2
        run("lab.py", "test")
        print(stage.name, "passed")
