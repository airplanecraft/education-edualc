"""Inspect the external exercise and run the acceptance suite.
Book: Chapter 14, section 14.2
Run: python lab.py check-start
"""
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def main(args):
    if args and args[0] == "check-start":
        from install_record import validate
        record = args[1] if len(args) == 2 else input("Installation record path: ")
        print(validate(record))
        target = ROOT / "today"
        if target.is_symlink() or (target.exists() and
                                   (not target.is_dir() or any(target.iterdir()))):
            raise ValueError("Expected an empty today directory. Use a fresh chapter copy.")
        target.mkdir(exist_ok=True)
        print("Ready: today/")
    elif args == ["test"]:
        return subprocess.call([sys.executable, "-m", "unittest", "discover", "-s", "checks", "-v"], cwd=ROOT)
    elif args == ["demo"]:
        return subprocess.call([sys.executable, "handoff.py"], cwd=ROOT)
    else:
        raise ValueError("Use check-start [record], test, or demo.")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main(sys.argv[1:]))
    except (ValueError, OSError) as error:
        raise SystemExit(str(error))
