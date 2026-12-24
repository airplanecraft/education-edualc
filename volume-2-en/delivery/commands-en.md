# Edualc, Volume II — Commands by section

Use these lines alongside each exercise. Some show intentional failures, sample IDs or old approvals. Use your own paths and request IDs. Never run this file as a script.

Use the full English companion at tag `book-v2-ch14.6`. Start in the directory named in each section. Enter slash commands at the assistant prompt.

## 1.2 Install Python and start the offline assistant

System terminal

```sh
python3.12 --version
```

PowerShell

```powershell
py -3.12 --version
```

System terminal

```sh
cd "path/to/ch01/start"
python lab.py check-start
python lab.py demo
```

## 1.3 Change one card and find out who can start

System terminal

```sh
python lab.py try --finish Web:T5
```

System terminal

```sh
python lab.py demo 1.2
python lab.py try --finish Web:T5
```

System terminal

```sh
python main.py ready Web
python main.py ready API
python main.py ready Docs
```

## 1.4 Send the assistant to the right directory

System terminal

```sh
python lab.py prepare search
```

System terminal

```sh
python lab.py test 1.4
```

System terminal

```sh
python -m edualc --learn
```

## 1.5 Decline once, then approve the edit and the test

In the text

```text
python lab.py test all
```

System terminal

```sh
python lab.py save-part
```

In the text

```text
python lab.py clone-lab
```

In the text

```text
python lab.py prepare search
```

In the text

```text
python lab.py save-part
```

System terminal

```sh
python lab.py import-part "path/to/copy/my-build/ch01/1"
```

In the text

```text
python lab.py save-part
```

In the text

```text
python lab.py prepare independent
```

## 2.1 Remember a project between runs

System terminal

```sh
cd ch02/start
python lab.py check-start
```

In the text

```text
python lab.py demo 2.1
```

In the text

```text
python lab.py demo 2.1
```

System terminal

```sh
python lab.py check-start
python lab.py demo 2.1
```

## 2.2 Choose between user, project and command-line settings

In the text

```text
python -m edualc --learn
```

In the text

```text
/config show
```

In the text

```text
/config show
```

In the text

```text
python -m edualc --learn --project API
```

System terminal

```sh
python -m edualc --learn --project API
```

Example text or assistant input

```text
/config show
/exit
```

System terminal

```sh
python -m edualc --learn --project Wbe
```

## 2.3 Let a project narrow permission

In the text

```text
python -m edualc --learn
```

Example text or assistant input

```text
/permissions
/propose
/approve
```

In the text

```text
/config show
```

## 2.4 Compare a script, a replay and a new model request

In the text

```text
python lab.py replay
```

In the text

```text
python lab.py replay "ready API"
```

In the text

```text
python lab.py replay history
```

System terminal

```sh
python lab.py replay "ready Web"
python lab.py replay "ready API"
```

In the text

```text
python -m edualc --learn
```

In the text

```text
/config show
```

In the text

```text
cd ../..
```

System terminal

```sh
python model_lab.py history
```

In the text

```text
python model_lab.py check
```

In the text

```text
cd ch02/start
```

In the text

```text
/config show
```

In the text

```text
python lab.py test all
```

In the text

```text
python lab.py save-part
```

## 3.1 Record what happens on either side of a tool call

Bash

```bash
python lab.py check-start
python lab.py demo 3.1
```

Bash

```bash
python lab.py test 3.1
python lab.py prepare interrupt
```

## 3.2 Reconstruct a session with /sessions and /trace

Bash

```bash
python lab.py demo 3.2
```

Bash

```bash
python lab.py test 3.1
python lab.py test 3.2
python lab.py damage tail
```

## 3.3 Implement /resume without repeating a write

Bash

```bash
python lab.py demo 3.3
```

Bash

```bash
python lab.py test 3.3
python lab.py interrupt
```

Bash

```bash
python lab.py
```

Bash

```bash
python lab.py prepare failed
python lab.py
```

Bash

```bash
python lab.py prepare interrupt
python lab.py interrupt
```

Example text or assistant input

```text
/sessions
/resume
/trace
```

Example text or assistant input

```text
/resume wrong-session
/sessions
/trace
```

## 3.4 Try another plan with /plan and /fork

Bash

```bash
python lab.py demo 3.4
python lab.py test 3.4
```

Example text or assistant input

```text
/plan filter the project then check status
/plan
/fork
```

Example text or assistant input

```text
/plan filter the project then inspect labels
/plan
```

Example text or assistant input

```text
/resume
/plan
/exit
```

## 3.5 Hand over a session without its conversation

Bash

```bash
python lab.py preflight rejected
python lab.py
```

Bash

```bash
python lab.py preflight rejected
python lab.py
```

Bash

```bash
python ../../solutions/ch03_ex1.py
```

## 4.1 What goes into the next request?

In the text

```text
python --version
```

In the text

```text
py -3.12
```

System terminal

```sh
python lab.py demo 4.1
python lab.py demo 4.2
```

System terminal

```sh
cd ch04/start
python lab.py check-start
python lab.py demo 4.1
```

In the text

```text
/load W7
```

System terminal

```sh
python lab.py session
```

Example text or assistant input

```text
/context
/exit
```

## 4.2 Implement /compact and choose what to keep

System terminal

```sh
python lab.py demo 4.2
```

In the text

```text
python lab.py session
```

In the text

```text
/load W7
```

In the text

```text
/compact 58
```

In the text

```text
/load W7
```

In the text

```text
/compact 57
```

In the text

```text
/load W7
```

In the text

```text
/compact 8
```

In the text

```text
/compact 90
```

## 4.3 Give a fresh session a project preference

In the text

```text
python lab.py session
```

In the text

```text
/memory add
```

In the text

```text
/memory list
```

In the text

```text
/memory add
```

In the text

```text
python lab.py session
```

In the text

```text
/memory list
```

In the text

```text
python lab.py check-start
```

Example text or assistant input

```text
/trace W7/A3
Why did W7/A3 report empty label?
/context
/trace W7/A3
/memory list
/exit
```

In the text

```text
/trace W7/A9
```

## 4.4 Filter by project before searching by keyword

In the text

```text
python lab.py session
```

In the text

```text
/project API
```

In the text

```text
/memory add
```

In the text

```text
/project Web
```

Example text or assistant input

```text
/memory find login
/context
/exit
```

In the text

```text
python lab.py session
```

In the text

```text
/memory find login
```

In the text

```text
/memory find LOGIN
```

In the text

```text
/memory list
```

In the text

```text
/project Web
```

## 4.5 Correct, recheck and forget a preference

In the text

```text
python lab.py session
```

In the text

```text
/memory find login
```

In the text

```text
/memory list
```

In the text

```text
/memory add
```

In the text

```text
/memory forget login
```

In the text

```text
/memory list
```

In the text

```text
/project API
```

In the text

```text
/memory list
```

In the text

```text
/memory list
```

System terminal

```sh
python lab.py test all
python lab.py save-part
```

## 5.1 Close the wrong T8 on purpose

System terminal

```sh
python lab.py check-start
python lab.py probe search
```

System terminal

```sh
python lab.py probe search --finish API:T8
```

System terminal

```sh
python lab.py probe search --finish Web:T8
```

## 5.2 Write instructions someone else can follow

System terminal

```sh
python lab.py test 5.2
```

## 5.3 List available skills and load one on request

System terminal

```sh
python lab.py
```

Example text or assistant input

```text
/skills list
/context
```

System terminal

```sh
python lab.py test 5.3
```

Example text or assistant input

```text
/skills run project:isolation
/context
```

## 5.4 Choose between two skills with the same name

In the text

```text
python lab.py
```

Example text or assistant input

```text
/skills run isolation
/context
/skills run user:isolation
/context
/skills run project:isolation
/context
```

In the text

```text
python lab.py check-start
```

In the text

```text
python lab.py demo all
```

System terminal

```sh
python lab.py test all
python lab.py save-part
```

System terminal

```sh
python ../../solutions/ch05_ex1.py
```

System terminal

```sh
python ../../solutions/ch05_ex2.py
```

## 6.1 Where does a check belong?

In the text

```text
python lab.py check-start
```

In the text

```text
python lab.py demo 6.1
```

## 6.2 Refuse the wrong target before writing

In the text

```text
python lab.py demo 6.2
```

In the text

```text
python lab.py test 6.1
```

In the text

```text
python lab.py probe wrong-root
```

Python example

```python
from pathlib import Path
from tempfile import TemporaryDirectory
from lab import initialize
import hooks as h
box = TemporaryDirectory()
root = Path(box.name)
initialize(root)
card = root / "card.txt"
print((root / "project.toml").read_text())
print(card.read_text())
```

Python example

```python
h.preview(root, "", "card.txt", "ready", "ready")
print(card.read_text())
```

Python example

```python
p = h.preview(root, "desk", "card.txt", "ready", "ready")
print(p["target"], p["content"], card.read_text())
```

Python example

```python
card.write_text("review")
h.write(root, p, True)
print(card.read_text())
```

Python example

```python
fresh = h.preview(root, "desk", "card.txt", "ready", "ready")
print(fresh["version"]["files"] == p["version"]["files"])
print(h.write(root, fresh, True), card.read_text())
```

Python example

```python
for name, old in p["version"]["files"].items():
    print(name, old == fresh["version"]["files"][name])
```

Python example

```python
other = root / "neighbor"
other.mkdir()
initialize(other)
(other / "card.txt").write_text("review")
print(h.stamp(other, "ready") == fresh["version"])
h.write(other, fresh, True)
print(card.read_text(), (other / "card.txt").read_text())
```

## 6.3 Run the approved test after the write

In the text

```text
python lab.py demo 6.3
```

In the text

```text
python lab.py test 6.3
```

Python example

```python
import importlib
importlib.reload(h)
```

Python example

```python
skipped = h.after_tool(root, "ready", False)
failed = h.after_tool(root, "ready!", True)
passed = h.after_tool(root, "ready", True)
print(skipped["status"], failed["status"], passed["status"])
print(repr(card.read_text()), repr(failed["version"]["input"]))
```

## 6.4 Distinguish failure, timeout and an expired report

In the text

```text
python lab.py probe timeout
```

In the text

```text
python lab.py test 6.4
```

Python example

```python
print(h.verify(root, "ready!", failed))
print(h.verify(root, "ready", passed))
print(h.verify(root, "ready!", passed))
```

Python example

```python
rules = root / "project.toml"
old_rules = rules.read_bytes()
rules.write_bytes(old_rules + b"# second review\n")
print(h.verify(root, "ready", passed))
print(repr(card.read_text()))
```

Python example

```python
rules.write_bytes(old_rules)
print(h.verify(root, "ready", passed))
box.cleanup()
exit()
```

In the text

```text
python lab.py test all
```

In the text

```text
python lab.py save-part
```

## 7.1 How many programs does a local lookup take?

System terminal

```sh
python -m venv env
```

System terminal

```sh
source env/bin/activate
```

System terminal

```sh
env\Scripts\activate.bat
```

System terminal

```sh
python -m pip install --no-index --find-links wheels -r requirements.txt
```

System terminal

```sh
python -m pip install -r requirements.txt
```

In the text

```text
python lab.py check-start
```

In the text

```text
python lab.py probe rules
```

## 7.2 Offer a Python function as a tool

In the text

```text
python lab.py probe server
```

## 7.3 Discover tools in Edualc

In the text

```text
python lab.py /mcp list
```

In the text

```text
python lab.py /mcp rules API
```

System terminal

```sh
python -m unittest test_client.RuleChecks.test_selection
```

## 7.4 Call one service and check its reply

In the text

```text
python lab.py /mcp team:rules API
```

In the text

```text
python lab.py /mcp archive:rules API
```

In the text

```text
python lab.py /mcp team:rules Docs
```

In the text

```text
python lab.py /mcp team:rules Doc
```

In the text

```text
python lab.py probe text
```

System terminal

```sh
python -m unittest test_client.RuleChecks.test_validation
```

## 7.5 Recover from a lost connection

In the text

```text
python lab.py probe disconnect
```

In the text

```text
python lab.py test all
```

In the text

```text
python lab.py save-part
```

System terminal

```sh
python ../../solutions/ch07_ex1.py
```

System terminal

```sh
python ../../solutions/ch07_ex2.py
```

## 8.1 What travels with a plugin?

In the text

```text
python -m venv env
```

In the text

```text
source env/bin/activate
```

System terminal

```sh
python -m pip install -r requirements.txt
```

System terminal

```sh
python -m pip install --no-index --find-links wheels -r requirements.txt
```

System terminal

```sh
python -c "import sys; print(sys.executable)"
```

In the text

```text
python lab.py check-start
```

Python example

```python
from pathlib import Path
import tomllib
package = Path("team-kit").resolve()
manifest = tomllib.loads((package / "plugin.toml").read_text())
print(package / manifest["skill"])
print(package / manifest["service"])
print((package / manifest["skill"]).read_text().splitlines()[0])
```

## 8.2 Install the files, then enable the entries

In the text

```text
python lab.py
```

Example text or assistant input

```text
/plugins inspect
/plugins install team-kit
/skills
```

In the text

```text
python lab.py
```

In the text

```text
/plugins enable team-kit
```

In the text

```text
/mcp list
```

In the text

```text
/rules Docs
```

## 8.3 Recover from a half-finished activation

In the text

```text
python lab.py sandbox plugin
```

In the text

```text
/plugins disable team-kit
```

In the text

```text
/plugins enable team-kit
```

In the text

```text
/mcp list
```

In the text

```text
/plugins remove team-kit
```

## 8.4 Move the package and remove it again

In the text

```text
python lab.py sandbox plugin
```

In the text

```text
/remember keep
```

In the text

```text
/plugins disable team-kit
```

In the text

```text
/plugins remove team-kit
```

In the text

```text
/plugins remove team-kit
```

In the text

```text
python lab.py test all
```

In the text

```text
python lab.py save-part
```

Python example

```python
from pathlib import Path
print(Path("memory.txt").read_text())
print(Path(".installed/team-kit").exists())
print(Path("team-kit/plugin.toml").read_text())
```

## 9.1 One task sheet, two ways to read it

In the text

```text
python lab.py preflight
```

In the text

```text
/approve W1
```

In the text

```text
/approve T1
```

In the text

```text
git --version
```

Bash

```bash
python lab.py check-start
python lab.py preview
```

Bash

```bash
python main.py ready API
python main.py ready Docs
```

Bash

```bash
python main.py board API
python main.py board Docs
```

## 9.2 Where did your first commit go?

In the text

```text
python lab.py init-repo
```

In the text

```text
python lab.py where
```

Bash

```bash
git status
git log -1 --oneline
git rev-parse HEAD
```

In the text

```text
git diff
```

In the text

```text
git rev-parse HEAD
```

In the text

```text
git add README.md
```

In the text

```text
git diff --cached
```

In the text

```text
git commit -m "Explain inputs"
```

In the text

```text
git status --short
```

In the text

```text
git diff --cached
```

In the text

```text
git diff
```

Bash

```bash
git restore --staged README.md
git status --short
```

In the text

```text
git commit -m "Describe project input"
```

In the text

```text
git show HEAD:README.md
```

In the text

```text
python lab.py init-repo
```

## 9.3 Give each teammate a working directory

Bash

```bash
git worktree add -b cli ../cli
git worktree add -b board ../board
git worktree list --porcelain
```

In the text

```text
git branch --show-current
```

In the text

```text
git log cli
```

In the text

```text
git rev-parse --git-common-dir
```

In the text

```text
git rev-parse --show-toplevel
```

In the text

```text
python lab.py where
```

Bash

```bash
git -C ../cli branch --show-current
git -C ../board branch --show-current
git branch --show-current
```

In the text

```text
git branch --list cli board
```

## 9.4 What does a passing title check prove?

Bash

```bash
python check.py cli --wiring
python check.py cli
git diff
git status --short
```

In the text

```text
git status --short
```

In the text

```text
git add cli_view.py
```

In the text

```text
git diff --cached
```

In the text

```text
git commit -m "List ready tasks by project"
```

In the text

```text
git rev-parse HEAD
```

In the text

```text
python check.py board --wiring
```

In the text

```text
python check.py board
```

In the text

```text
git diff
```

In the text

```text
git add board_view.py
```

In the text

```text
git commit -m "Show ready and waiting columns"
```

In the text

```text
git show --stat cli
```

In the text

```text
git show --stat board
```

In the text

```text
python lab.py probe coverage
```

In the text

```text
python lab.py test all
```

In the text

```text
python lab.py save-part
```

In the text

```text
python check.py board
```

In the text

```text
git diff
```

## 9.5 What stays after you remove a directory?

In the text

```text
git -C ../cli status --short
```

Bash

```bash
git worktree remove ../cli
git worktree list
git branch
git rev-parse cli
```

In the text

```text
git worktree add ../cli cli
```

In the text

```text
git -C ../cli log -1 --oneline
```

In the text

```text
git status --short
```

In the text

```text
git diff
```

In the text

```text
git worktree remove ../cli
```

In the text

```text
git worktree list
```

In the text

```text
git add handoff.txt
```

In the text

```text
git diff --cached
```

In the text

```text
git commit -m "Save shift handoff"
```

In the text

```text
git show cli:handoff.txt
```

Bash

```bash
git diff --name-only main...cli
git diff --name-only main...board
```

## 10.1 Build /worktrees from Git output

Bash

```bash
python lab.py check-start
python lab.py init-repo --pair
```

In the text

```text
git worktree list --porcelain
```

Bash

```bash
git -C ../cli status --porcelain
git -C ../board status --porcelain
```

Python example

```python
import os, subprocess
raw = subprocess.check_output(["git", "worktree", "list", "--porcelain", "-z"])
record = os.fsdecode(raw).rstrip("\0").split("\0\0")[0]
print(repr(record))
for item in record.split("\0"):
    key, _, value = item.partition(" ")
    print(key, repr(value))
```

In the text

```text
git rev-parse --show-toplevel
```

## 10.2 Keep the conversation on the left and status on the right

Python example

```python
from sidebar import layout
print([layout(width, True) for width in (79, 80, 81)])
```

## 10.3 Keep an older result from replacing a newer one

In the text

```text
git -C ../cli status --porcelain
```

Bash

```bash
python lab.py probe delayed
python lab.py chat
```

In the text

```text
git -C ../cli diff
```

Bash

```bash
cd ../cli
python check.py cli --wiring
python check.py cli
git add cli_view.py
git diff --cached
git commit -m "List ready tasks by project"
cd ../main
```

Python example

```python
from sidebar import State
st = State()
rows = {"cli": ("cli", "abcd", False)}
st.accept(5, rows, "09:00")
st.accept(7, None, "09:01")
print(st.seq, st.success, list(st.rows), st.stale)
st.accept(6, {}, "09:02")
print(st.seq, st.success, list(st.rows), st.stale)
```

## 10.4 Implement /worktrees history

In the text

```text
git -C ../cli status --porcelain
```

Bash

```bash
git worktree remove ../cli
```

Bash

```bash
git worktree add ../cli cli
```

In the text

```text
git -C ../cli status --porcelain
```

In the text

```text
git -C ../cli status --short
```

In the text

```text
git -C ../cli diff
```

In the text

```text
git worktree list
```

In the text

```text
python lab.py test all
```

In the text

```text
python lab.py save-part
```

## 11.1 When is one assistant enough?

Bash

```bash
cd ch11/end
python lab.py compare-plan
```

## 11.2 Give one worker a task

Bash

```bash
python lab.py init
python lab.py
```

Example text or assistant input

```text
/tasks add cli
/tasks run serial
/agents
/tasks
```

In the text

```text
python check.py cli
```

In the text

```text
git status --short
```

In the text

```text
git rev-parse HEAD
```

## 11.3 Choose what the child receives

Bash

```bash
python lab.py init
python lab.py draft cli
```

Python example

```python
from core import ready
```

Python example

```python
TITLE = "Ready"
```

Python example

```python
def view(project):
    return ready(project)
```

In the text

```text
python lab.py
```

In the text

```text
/tasks add cli --draft
```

In the text

```text
/tasks run serial
```

In the text

```text
git diff
```

In the text

```text
python check.py cli
```

In the text

```text
python lab.py draft board
```

In the text

```text
/tasks select board
```

## 11.4 Collect two proposals and approve them separately

In the text

```text
python lab.py probe queue
```

In the text

```text
cd ../start
```

Python example

```python
import multiprocessing as mp
import os
from multiprocessing.connection import wait
```

Bash

```bash
python lab.py test all
python lab.py init
python lab.py
```

Example text or assistant input

```text
/tasks add cli
/tasks add board
/tasks run parallel
/tasks select board
/diff
```

## 11.5 Who gets the last model call?

Example text or assistant input

```text
/usage reserve board
/usage reserve cli
/usage
/usage unknown board
```

In the text

```text
python lab.py
```

In the text

```text
python lab.py init
```

## 11.6 Repair the failed task

In the text

```text
python lab.py draft cli
```

In the text

```text
/tasks add cli --draft
```

In the text

```text
/tasks add board --draft
```

In the text

```text
git rev-parse HEAD
```

In the text

```text
git diff
```

In the text

```text
python check.py board
```

In the text

```text
/tasks revise
```

In the text

```text
python check.py cli
```

In the text

```text
python check.py board
```

In the text

```text
git diff
```

## 11.7 Cancel and recover work on both branches

In the text

```text
/tasks cancel cli
```

In the text

```text
/tasks run parallel
```

Bash

```bash
python lab.py interrupt pair
```

In the text

```text
/tasks run parallel
```

In the text

```text
git diff
```

In the text

```text
python lab.py
```

Bash

```bash
python check.py cli
git add cli_view.py
git commit -m "Implement view"
git rev-parse HEAD
```

Bash

```bash
python check.py board
git add board_view.py
git commit -m "Implement view"
git rev-parse HEAD
```

In the text

```text
python lab.py test all
```

In the text

```text
python lab.py save-part
```

In the text

```text
python lab.py interrupt pair --first board
```

## 12.1 Both branches passed. Which commit do you accept?

Bash

```bash
cd ch12/start
python lab.py check-start
python lab.py init-repo --completed
```

Bash

```bash
git -C ../cli log -1 --oneline
git -C ../board log -1 --oneline
git -C ../cli status --porcelain
git -C ../board status --porcelain
git merge --no-edit cli
git merge --no-edit board
git log --graph --oneline --all
git merge-base --is-ancestor cli HEAD
echo $?
git merge-base --is-ancestor board HEAD
echo $?
```

## 12.2 Why does an API heading sit above Web tickets?

Bash

```bash
python check.py cli
python check.py board
python main.py ready API
python main.py board API
```

Bash

```bash
git diff -- main.py
git add main.py
git commit -m "Route selected board project"
```

## 12.3 How do you catch two views making the same mistake?

In the text

```text
python lab.py assess
```

System terminal

```sh
cd ..
python crosscheck.py
cd start
python lab.py assess
```

## 12.4 How long did the two branch checks take?

Bash

```bash
python lab.py compare
```

## 12.5 Which model draft would you approve?

In the text

```text
cd ../..
```

System terminal

```sh
python compare.py first
python compare.py replay
```

In the text

```text
python model_lab.py history
```

In the text

```text
python lab.py demo
```

## 12.6 What happens if the planner asks to read the rules?

In the text

```text
cd ../..
```

System terminal

```sh
python model_lab.py check
```

System terminal

```sh
python tests/test_model_lab.py
```

System terminal

```sh
python dispatch.py replay
```

System terminal

```sh
cd ch12/start
python lab.py test all
python lab.py save-part
```

## 13.1 Assemble one assistant from twelve chapters

In the text

```text
python lab.py check-start
```

In the text

```text
python lab.py test all
```

In the text

```text
python lab.py test all
```

In the text

```text
python lab.py save-part
```

In the text

```text
python lab.py assemble --mine
```

In the text

```text
python lab.py assemble --reference
```

## 13.2 Build a wheel and locate the installed code

In the text

```text
python lab.py build --mine
```

In the text

```text
python lab.py install-check --mine
```

Terminal

```text
python -I -c "import edualc; print(edualc.__file__)"
```

## 13.3 Reject the board draft and resume with fresh approvals

In the text

```text
python lab.py acceptance --mine
```

Example text or assistant input

```text
/tasks select board
/diff
/reject W1
```

Example text or assistant input

```text
/tasks resubmit
/diff
/approve W1
```

## 13.4 Install the accepted build from a handoff directory

In the text

```text
python lab.py select-build --mine
```

In the text

```text
python lab.py init-repo --integrated
```

In the text

```text
git status --short
```

In the text

```text
git rev-parse HEAD
```

In the text

```text
python lab.py export
```

Terminal

```text
python lab.py verify-release
python lab.py install
python lab.py handoff-check --target delivered
```

## 13.6 Change the sample and repeat acceptance elsewhere

In the text

```text
python lab.py verify-release
```

In the text

```text
python lab.py install
```

In the text

```text
python lab.py handoff-check --target delivered
```

Terminal

```text
python lab.py handoff-check --target delivered --profile alternate
```

In the text

```text
python lab.py verify-release
```

## 14.1 Turn a change request into two acceptance tests

System terminal

```sh
python lab.py check-start
python lab.py select-build --mine
python lab.py probe stale-binding
```

In the text

```text
python lab.py select-build --reference
```

System terminal

```sh
python lab.py init-repo --pair
```

In the text

```text
git status --short --branch
```

## 14.2 Write two candidates outside the worktrees

In the text

```text
git status --short
```

In the text

```text
python lab.py work
```

Example text or assistant input

```text
/tasks add cli
/tasks add board
/tasks
/tasks run parallel
```

In the text

```text
/tasks select cli
```

In the text

```text
/tasks select board
```

## 14.3 Recover from a stop and repair the integrated program

In the text

```text
git diff
```

In the text

```text
python lab.py work
```

In the text

```text
python check.py cli
```

In the text

```text
python check.py board
```

In the text

```text
/tasks revise
```

System terminal

```sh
git add cli_view.py
git commit -m "Return ready tickets for the selected project"
git show --stat
```

System terminal

```sh
git add board_view.py
git commit -m "Return both board columns for the selected project"
git show --stat
```

System terminal

```sh
git merge --no-edit cli
git merge --no-edit board
git log --oneline -4
git status --short --branch
```

System terminal

```sh
python main.py ready Mobile
python main.py board Mobile
python main.py ready Ops
python main.py board Ops
python main.py ready Archive
python main.py board Archive
```

In the text

```text
git diff
```

In the text

```text
git add main.py
```

In the text

```text
git commit -m "Route the requested project to its board"
```

In the text

```text
git status --porcelain
```

## 14.4 Have a recipient change the input

In the text

```text
python lab.py export
```

System terminal

```sh
python lab.py verify-release
python lab.py install
python lab.py handoff-check --target delivered
```

System terminal

```sh
python lab.py handoff-check --target delivered --profile blind
```

