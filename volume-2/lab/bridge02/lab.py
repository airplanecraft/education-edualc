"""Section 2.1 editorial prototype, separate from the chapter release."""
import sys
import tomllib
from pathlib import Path

from views import groups, labels, TASKS

root = Path(__file__).resolve().parent
config = root / "project.toml"


def choose_project():
    if not config.exists():
        return input("Project [Web/API/Docs]: ").strip()
    try:
        return tomllib.loads(config.read_text(encoding="utf-8"))["project"]
    except (KeyError, tomllib.TOMLDecodeError):
        raise SystemExit("Check project in project.toml")


if sys.argv[1:] == ["check-start"]:
    print(f"Python {sys.version.split()[0]} | {root}")
    print("Target: bundled TaskFlow |", "project.toml" if config.exists() else "manual")
elif sys.argv[1:] == ["demo", "2.1"]:
    name = choose_project()
    if name not in ("Web", "API", "Docs"):
        raise SystemExit("Unknown project: select Web, API or Docs")
    print(name, "ready:", labels(groups(TASKS, name)[1]))
else:
    raise SystemExit("Use check-start or demo 2.1")
