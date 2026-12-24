"""Walk from the typeset listing to the editorial prototype of section 2.1."""
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

book = Path(__file__).resolve().parents[1]
source = book / "code/ch01"
pdf = book / "delivery/edualc-2-zh-ch01.pdf"
text = subprocess.check_output(["pdftotext", "-layout", pdf, "-"], text=True)
listing = text[text.index("def select_target("):].split("return target.resolve()")[0]
listing += "return target.resolve()\n"


def run(folder, *args, stdin="", fail=False):
    result = subprocess.run([sys.executable, *args], cwd=folder, input=stdin,
                            capture_output=True, text=True,
                            env=dict(os.environ, OFFLINE="1", TMPDIR=str(folder.parents[1])))
    assert result.returncode == int(fail), (args, result.stderr)
    return (result.stderr if fail else result.stdout).strip()


for skip in (False, True):
    with tempfile.TemporaryDirectory() as temp:
        root = Path(temp)
        if not skip:
            one = root / "ch01/start"
            shutil.copytree(source / "start", one, ignore=shutil.ignore_patterns("__pycache__", ".binding"))
            (one / "entry.py").write_text("from pathlib import Path\n" + listing)
            run(one, "lab.py", "prepare", "independent")
            out = run(one, "-m", "edualc", "--learn",
                      stdin="/diff\n/reject\n/propose\n/diff\n/approve\n/verify\n/approve-tests\n/exit\n")
            assert "PASS R4" in out
            saved = Path(run(one, "lab.py", "save-part").splitlines()[-1])
            snapshot = {p.name: p.read_bytes() for p in saved.iterdir()}
        two = root / "ch02/start"
        shutil.copytree(source / "end", two, ignore=shutil.ignore_patterns("__pycache__", ".binding"))
        shutil.copyfile(book / "lab/bridge02/lab.py", two / "lab.py")
        assert "manual" in run(two, "lab.py", "check-start")
        demo = ["lab.py", "demo", "2.1"]
        manual = run(two, *demo, stdin="Web\n")
        assert "Web ready: T5 Export report" in manual
        config = two / "project.toml"
        for line in ('project = "Wbe"', 'name = "Web"', 'project = Web'):
            config.write_text(line)
            assert "project" in run(two, *demo, fail=True)
        for name, expected in (("Web", "T5 Export report"), ("API", "T8 Login token"), ("Docs", "EMPTY")):
            config.write_text(f'project = "{name}"\n')
            assert run(two, *demo) == f"{name} ready: {expected}"
        if not skip:
            assert snapshot == {p.name: p.read_bytes() for p in saved.iterdir()}
        print("PASS", "direct" if skip else "from PDF + R4 + saved part", "manual, config, errors, Web/API/Docs")
