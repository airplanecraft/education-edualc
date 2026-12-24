"""Exercise the reader package using a disposable copy and the chapter end solutions."""
import json, os, shutil, subprocess, sys, tempfile
from pathlib import Path
from validate import code, exercise
from parts import copy_files
sys.path.insert(0,str(code / "kit"))
import assembly, install
with tempfile.TemporaryDirectory(prefix="book-test-") as tmp:
    root=Path(tmp)
    layout=json.loads((code/'modules.json').read_text())
    for key,info in layout.items():
        exercise(root,key,info)
    shutil.copytree(code/"kit",root/"kit",ignore=shutil.ignore_patterns("__pycache__"))
    shutil.copytree(code/"baseline/final/wheelhouse",root/"baseline/final/wheelhouse")
    assembly.BASE=root
    assembly.HOME=root/"my-build"
    assembly.TOOLS=root/"baseline/final/wheelhouse"
    try:
        assembly.collect("ch01",["entry.py"],"mine")
        revision=root/"my-build/ch03/2"
        (revision/"session.py").write_text("changed")
        assembly.collect("ch03",["session.py"],"mine")
        raise AssertionError("changed file accepted")
    except SystemExit as e:
        assert "digest" in str(e)
        shutil.copyfile(root/"ch03/end/session.py",revision/"session.py")
    if len(layout)!=12:
        print("Partial rehearsal only",len(layout))
        package=root/"partial/edualc"
        shutil.copytree(root/"kit/runtime",package,ignore=shutil.ignore_patterns("__pycache__"))
        for key,info in layout.items():
            copy_files(assembly.collect(key,info["modules"],"mine"),package,info["modules"])
        (package/"identity.json").write_text('{"mode":"test","id":"partial"}')
        files={p.name:install.sha(p) for p in package.iterdir() if p.is_file()}
        assembly.store(package.parent/"manifest.json",dict(installed=files,id="partial"))
        (assembly.HOME/"current-mine").write_text(str(package.parent))
        shutil.copyfile(root/"kit/pyproject.toml",package.parent/"pyproject.toml")
        folder=package.parent
    else:
        folder=assembly.assemble("mine")
    assembly.build_wheel("mine")
    env=install.install(folder)
    try:
        py=install.installed(folder)
        for command in ("/status","/check"):
            subprocess.run([py,"-I","-m","edualc",command],cwd=env,check=True)
        with next(folder.glob('*.whl')).open('ab') as f:
            f.write(b'changed')
        try:
            install.installed(folder)
            raise AssertionError("tampered wheel accepted")
        except SystemExit as e:
            assert "Wheel mismatch" in str(e)
        print("PASS: outside import, installed checks and modified wheel rejection")
    finally:
        shutil.rmtree(env)
