# 从零构建编程智能体（下册） · 命令与输入速查

按小节回查书中带格式的命令和示例。每个框都要结合书中的前置步骤、当前目录和提示符使用。请逐步操作，遇到占位路径、请求号或项目路径时，先换成自己的值。含错误演示、可选安装与联网步骤。

配套代码选一种获取方式即可。直接解压 books-edualc-2.zip 可以做完全部离线实验。若要查询每章历史，在存放 Git 存档的目录运行下面的命令，目标文件夹需要尚未创建。

```sh
git clone books-edualc-2.bundle books-edualc-2
cd books-edualc-2
git tag --list "book-v2-ch*"
```

完整版本包含第 14 章题解勘误及第 12、13 章模型实验，标签为 `book-v2-ch14.2`。查看旧版可用 `git show book-v2-ch04:ch04/README.md`，当前练习文件会保留原样。

## 1.2 安装 Python，启动离线助手

系统终端

```sh
python3.12 --version
```

PowerShell

```powershell
py -3.12 --version
```

系统终端

```sh
cd "path/to/ch01/start"
python lab.py check-start
python lab.py demo
```

## 1.3 改一张卡，看看谁能开工

系统终端

```sh
python lab.py try --finish Web:T5
```

系统终端

```sh
python lab.py demo 1.2
python lab.py try --finish Web:T5
```

系统终端

```sh
python main.py ready Web
python main.py ready API
python main.py ready Docs
```

## 1.4 让助手进对目录

系统终端

```sh
python lab.py prepare search
```

系统终端

```sh
python lab.py test 1.4
```

系统终端

```sh
python -m edualc --learn
```

## 1.5 拒绝一次，再分别批准修改和测试

正文中的命令片段

```text
python lab.py test all
```

系统终端

```sh
python lab.py save-part
```

正文中的命令片段

```text
python lab.py clone-lab
```

正文中的命令片段

```text
python lab.py prepare search
```

正文中的命令片段

```text
python lab.py save-part
```

系统终端

```sh
python lab.py import-part "path/to/copy/my-build/ch01/1"
```

正文中的命令片段

```text
python lab.py save-part
```

正文中的命令片段

```text
python lab.py prepare independent
```

## 2.1 从一次重复输入写出第一份 TOML

正文中的命令片段

```text
python lab.py check-start
```

正文中的命令片段

```text
python lab.py demo 2.1
```

系统终端

```sh
python lab.py check-start
python lab.py demo 2.1
```

## 2.2 用户、项目与命令行的优先级

正文中的命令片段

```text
python -m edualc --learn
```

正文中的命令片段

```text
/config show
```

正文中的命令片段

```text
python -m edualc --learn --project API
```

正文中的命令片段

```text
/config show
```

系统终端

```sh
python -m edualc --learn --project API
```

助手中的输入

```text
/config show
/exit
```

系统终端

```sh
python -m edualc --learn --project Wbe
```

## 2.3 让项目收紧权限，禁止自行放宽

助手中的输入

```text
/permissions
/propose
/approve
```

## 2.4 从脚本切换到回放，何时才需要真实模型？

正文中的命令片段

```text
python lab.py replay
```

正文中的命令片段

```text
python lab.py replay "ready API"
```

正文中的命令片段

```text
python lab.py replay history
```

系统终端

```sh
python lab.py replay "ready Web"
python lab.py replay "ready API"
```

系统终端

```sh
python model_lab.py history
```

正文中的命令片段

```text
python model_lab.py check
```

正文中的命令片段

```text
python lab.py test all
```

正文中的命令片段

```text
python lab.py save-part
```

## 3.1 记录一次工具调用的前后

正文中的命令片段

```text
python lab.py check-start
```

正文中的命令片段

```text
python lab.py demo 3.1
```

正文中的命令片段

```text
python lab.py test 3.1
```

正文中的命令片段

```text
python lab.py prepare interrupt
```

## 3.2 从日志重建 /sessions 与 /trace

正文中的命令片段

```text
python lab.py demo 3.2
```

正文中的命令片段

```text
python lab.py test 3.1
```

正文中的命令片段

```text
python lab.py test 3.2
```

正文中的命令片段

```text
python lab.py damage tail
```

系统终端 · Bash

```bash
python lab.py demo 3.2
python lab.py test 3.2
```

## 3.3 实现 /resume，避免重复写入

正文中的命令片段

```text
python lab.py demo 3.3
```

正文中的命令片段

```text
python lab.py test 3.3
```

正文中的命令片段

```text
python lab.py interrupt
```

正文中的命令片段

```text
python lab.py
```

正文中的命令片段

```text
python lab.py prepare failed
```

正文中的命令片段

```text
python lab.py
```

系统终端 · Bash

```bash
python lab.py prepare interrupt
python lab.py interrupt
```

系统终端 · Bash

```bash
python lab.py
```

助手中的输入

```text
/sessions
/resume
/trace
```

助手中的输入

```text
/resume wrong-session
/sessions
/trace
```

## 3.4 用 /plan 和 /fork 尝试另一种修法

正文中的命令片段

```text
python lab.py demo 3.4
```

正文中的命令片段

```text
python lab.py test 3.4
```

正文中的命令片段

```text
python lab.py
```

助手中的输入

```text
/plan 先筛项目再查状态
/plan
/fork
```

助手中的输入

```text
/plan 先筛项目再查标签
/plan
```

助手中的输入

```text
/resume
/plan
/exit
```

## 3.5 没有原对话，如何交班？

正文中的命令片段

```text
python lab.py preflight rejected
```

正文中的命令片段

```text
python lab.py test 3.5
```

系统终端 · Bash

```bash
python lab.py preflight rejected
python lab.py
```

正文中的命令片段

```text
python lab.py test all
```

正文中的命令片段

```text
python lab.py save-part
```

正文中的命令片段

```text
python ../../solutions/ch03_ex1.py
```

## 4.1 拆开下一次模型请求

系统终端

```sh
python lab.py demo 4.1
python lab.py demo 4.2
```

系统终端

```sh
cd ch04/start
python lab.py check-start
python lab.py demo 4.1
```

系统终端

```sh
python lab.py session
```

助手中的输入

```text
/context
/exit
```

正文中的命令片段

```text
python lab.py session
```

正文中的命令片段

```text
python lab.py demo 4.1
```

## 4.2 实现 /compact，保留哪些原文？

系统终端

```sh
python lab.py demo 4.2
```

正文中的命令片段

```text
python lab.py session
```

## 4.3 让新会话记住一条项目约定

正文中的命令片段

```text
python lab.py session
```

正文中的命令片段

```text
python lab.py session
```

助手中的输入

```text
/trace W7/A3
Why did W7/A3 report empty label?
/context
/trace W7/A3
/memory list
/exit
```

正文中的命令片段

```text
python lab.py session
```

## 4.4 先按项目过滤，再按关键词检索

切换到 API 后，用大写关键词检查检索范围。

```text
/memory find LOGIN
```

正文中的命令片段

```text
python lab.py session
```

助手中的输入

```text
/memory find login
/context
/exit
```

正文中的命令片段

```text
python lab.py session
```

## 4.5 纠正、过期与忘记

正文中的命令片段

```text
python lab.py session
```

系统终端

```sh
python lab.py test all
python lab.py save-part
```

## 5.1 先手工复现一次跨项目串单

正文中的命令片段

```text
python lab.py check-start
```

正文中的命令片段

```text
python lab.py probe search
```

系统终端

```sh
python lab.py probe search --finish API:T8
```

正文中的命令片段

```text
python lab.py probe search --finish Web:T8
```

正文中的命令片段

```text
python lab.py check-start
```

## 5.2 写一份可执行的检查步骤

正文中的命令片段

```text
python lab.py test 5.2
```

## 5.3 实现 /skills，从发现到按需加载

按项目来源运行技能。若做改名实验，先记下正常输出。

```text
/skills run project:isolation
```

正文中的命令片段

```text
python lab.py
```

正文中的命令片段

```text
python lab.py test 5.3
```

## 5.4 同名技能与错误目录

正文中的命令片段

```text
python lab.py check-start
```

正文中的命令片段

```text
python lab.py demo all
```

正文中的命令片段

```text
python lab.py test all
```

正文中的命令片段

```text
python lab.py save-part
```

正文中的命令片段

```text
python ../../solutions/ch05_ex1.py
```

正文中的命令片段

```text
python ../../solutions/ch05_ex2.py
```

## 6.1 在工具执行前后留两个入口

正文中的命令片段

```text
python lab.py check-start
```

正文中的命令片段

```text
python lab.py demo 6.1
```

## 6.2 写入前拒绝错误的目标

正文中的命令片段

```text
python lab.py demo 6.2
```

正文中的命令片段

```text
python lab.py test 6.1
```

正文中的命令片段

```text
python lab.py probe wrong-root
```

Python 示例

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

Python 示例

```python
h.preview(root, "", "card.txt", "ready", "ready")
print(card.read_text())
```

Python 示例

```python
p = h.preview(root, "desk", "card.txt", "ready", "ready")
print(p["target"], p["content"], card.read_text())
```

Python 示例

```python
card.write_text("review")
h.write(root, p, True)
print(card.read_text())
```

Python 示例

```python
fresh = h.preview(root, "desk", "card.txt", "ready", "ready")
print(fresh["version"]["files"] == p["version"]["files"])
print(h.write(root, fresh, True), card.read_text())
```

Python 示例

```python
for name, old in p["version"]["files"].items():
    print(name, old == fresh["version"]["files"][name])
```

Python 示例

```python
other = root / "neighbor"
other.mkdir()
initialize(other)
(other / "card.txt").write_text("review")
print(h.stamp(other, "ready") == fresh["version"])
h.write(other, fresh, True)
print(card.read_text(), (other / "card.txt").read_text())
```

## 6.3 写入后运行已获批的测试

正文中的命令片段

```text
python lab.py demo 6.3
```

正文中的命令片段

```text
python lab.py test 6.3
```

Python 示例

```python
import importlib
importlib.reload(h)
```

Python 示例

```python
skipped = h.after_tool(root, "ready", False)
failed = h.after_tool(root, "ready!", True)
passed = h.after_tool(root, "ready", True)
print(skipped["status"], failed["status"], passed["status"])
print(repr(card.read_text()), repr(failed["version"]["input"]))
```

## 6.4 检查失败、超时或报告过期

正文中的命令片段

```text
python lab.py probe timeout
```

正文中的命令片段

```text
python lab.py test 6.4
```

Python 示例

```python
print(h.verify(root, "ready!", failed))
print(h.verify(root, "ready", passed))
print(h.verify(root, "ready!", passed))
```

Python 示例

```python
rules = root / "project.toml"
old_rules = rules.read_bytes()
rules.write_bytes(old_rules + b"# second review\n")
print(h.verify(root, "ready", passed))
print(repr(card.read_text()))
```

Python 示例

```python
rules.write_bytes(old_rules)
print(h.verify(root, "ready", passed))
box.cleanup()
exit()
```

正文中的命令片段

```text
python lab.py test all
```

正文中的命令片段

```text
python lab.py save-part
```

## 7.1 一次本地查询需要几个进程？

正文中的命令片段

```text
python -m venv env
```

正文中的命令片段

```text
source env/bin/activate
```

系统终端

```sh
python -m pip install --no-index --find-links wheels -r requirements.txt
```

系统终端

```sh
python -m pip install -r requirements.txt
```

正文中的命令片段

```text
python lab.py check-start
```

正文中的命令片段

```text
python lab.py probe rules
```

## 7.2 把现有 Python 函数暴露为 MCP 工具

正文中的命令片段

```text
python lab.py probe server
```

## 7.3 在 Edualc 中发现工具

正文中的命令片段

```text
python lab.py /mcp list
```

正文中的命令片段

```text
python lab.py /mcp rules API
```

系统终端

```sh
python -m unittest test_client.RuleChecks.test_selection
```

## 7.4 指定服务调用并验证响应

正文中的命令片段

```text
python lab.py /mcp team:rules API
```

正文中的命令片段

```text
python lab.py probe text
```

系统终端

```sh
python -m unittest test_client.RuleChecks.test_validation
```

## 7.5 服务断开后怎样继续？

正文中的命令片段

```text
python lab.py probe disconnect
```

正文中的命令片段

```text
python lab.py test all
```

正文中的命令片段

```text
python lab.py save-part
```

系统终端

```sh
python ../../solutions/ch07_ex1.py
```

系统终端

```sh
python ../../solutions/ch07_ex2.py
```

## 8.1 设计一个能搬走的插件目录

正文中的命令片段

```text
python -m venv env
```

正文中的命令片段

```text
source env/bin/activate
```

系统终端

```sh
python -m pip install -r requirements.txt
```

系统终端

```sh
python -m pip install --no-index --find-links wheels -r requirements.txt
```

系统终端

```sh
python -c "import sys; print(sys.executable)"
```

正文中的命令片段

```text
python lab.py check-start
```

Python 示例

```python
from pathlib import Path
import tomllib
package = Path("team-kit").resolve()
manifest = tomllib.loads((package / "plugin.toml").read_text())
print(package / manifest["skill"])
print(package / manifest["service"])
print((package / manifest["skill"]).read_text().splitlines()[0])
```

## 8.2 安装与启用分两步走

正文中的命令片段

```text
python lab.py
```

正文中的命令片段

```text
/plugins inspect
```

正文中的命令片段

```text
/plugins install team-kit
```

正文中的命令片段

```text
/plugins enable team-kit
```

正文中的命令片段

```text
/mcp list
```

正文中的命令片段

```text
/rules Docs
```

## 8.3 启用到一半，怎样恢复原状？

正文中的命令片段

```text
python lab.py sandbox plugin
```

正文中的命令片段

```text
/plugins disable team-kit
```

正文中的命令片段

```text
/mcp list
```

## 8.4 换个项目，再卸载一次

正文中的命令片段

```text
python lab.py sandbox plugin
```

正文中的命令片段

```text
/remember keep
```

正文中的命令片段

```text
/plugins disable team-kit
```

正文中的命令片段

```text
/plugins remove team-kit
```

正文中的命令片段

```text
python lab.py test all
```

正文中的命令片段

```text
python lab.py save-part
```

## 9.1 一份任务单，两种读法

正文中的命令片段

```text
python lab.py preflight
```

正文中的命令片段

```text
git --version
```

正文中的命令片段

```text
git --version
```

正文中的命令片段

```text
python lab.py check-start
```

正文中的命令片段

```text
python lab.py preview
```

系统终端 · Bash

```bash
python main.py ready API
python main.py ready Docs
```

系统终端 · Bash

```bash
python main.py board API
python main.py board Docs
```

## 9.2 你的第一次提交在哪里

正文中的命令片段

```text
python lab.py init-repo
```

正文中的命令片段

```text
python lab.py where
```

正文中的命令片段

```text
git status
```

正文中的命令片段

```text
git log -1 --oneline
```

正文中的命令片段

```text
git rev-parse HEAD
```

正文中的命令片段

```text
git diff
```

正文中的命令片段

```text
git add README.md
```

正文中的命令片段

```text
git diff --cached
```

正文中的命令片段

```text
git diff
```

正文中的命令片段

```text
git commit -m "Explain inputs"
```

系统终端 · Bash

```bash
git restore --staged README.md
git status --short
```

正文中的命令片段

```text
git show HEAD:README.md
```

## 9.3 给两人各开一棵树

系统终端 · Bash

```bash
git worktree add -b cli ../cli
git worktree add -b board ../board
git worktree list --porcelain
```

正文中的命令片段

```text
git branch --show-current
```

正文中的命令片段

```text
git rev-parse --git-common-dir
```

正文中的命令片段

```text
git rev-parse --show-toplevel
```

系统终端 · Bash

```bash
git -C ../cli branch --show-current
git -C ../board branch --show-current
git branch --show-current
```

正文中的命令片段

```text
git branch --list cli board
```

## 9.4 一个标题能证明多少

系统终端 · Bash

```bash
python check.py cli --wiring
python check.py cli
git diff
git status --short
```

正文中的命令片段

```text
git status --short
```

正文中的命令片段

```text
git add cli_view.py
```

正文中的命令片段

```text
git diff --cached
```

正文中的命令片段

```text
git commit -m "List ready tasks by project"
```

正文中的命令片段

```text
git rev-parse HEAD
```

正文中的命令片段

```text
python check.py board --wiring
```

正文中的命令片段

```text
python check.py board
```

正文中的命令片段

```text
git diff
```

正文中的命令片段

```text
git add board_view.py
```

正文中的命令片段

```text
git commit -m "Show ready and waiting columns"
```

正文中的命令片段

```text
git show --stat cli
```

正文中的命令片段

```text
git show --stat board
```

正文中的命令片段

```text
python lab.py probe coverage
```

正文中的命令片段

```text
python lab.py test all
```

正文中的命令片段

```text
python lab.py save-part
```

正文中的命令片段

```text
git diff
```

## 9.5 收起目录以后还能找回什么

正文中的命令片段

```text
git -C ../cli status --short
```

系统终端 · Bash

```bash
git worktree remove ../cli
git worktree list
git branch
git rev-parse cli
```

正文中的命令片段

```text
git worktree add ../cli cli
```

正文中的命令片段

```text
git diff
```

正文中的命令片段

```text
git show cli:handoff.txt
```

系统终端 · Bash

```bash
git diff --name-only main...cli
git diff --name-only main...board
```

## 10.1 从 Git 输出构造 /worktrees

系统终端 · Bash

```bash
python lab.py check-start
python lab.py init-repo --pair
```

正文中的命令片段

```text
git worktree list --porcelain
```

正文中的命令片段

```text
git -C ../cli status --porcelain
```

正文中的命令片段

```text
git -C ../board status --porcelain
```

Python 示例

```python
import os, subprocess
raw = subprocess.check_output(["git", "worktree", "list", "--porcelain", "-z"])
record = os.fsdecode(raw).rstrip("\0").split("\0\0")[0]
print(repr(record))
for item in record.split("\0"):
    key, _, value = item.partition(" ")
    print(key, repr(value))
```

正文中的命令片段

```text
git rev-parse --show-toplevel
```

## 10.2 把会话留在左边，把状态放在右边

**图 10.2 的横向对照**

这是列宽示意。每格代表一列，竖线标记右栏起点，不占终端列数。请用等宽字体查看。

```text
100 columns
Conversation 66                                                   |Worktrees 34
==================================================================|----------------------------------

80 columns
Conversation 46                               |Worktrees 34
==============================================|----------------------------------

79 columns
Conversation 79
===============================================================================

```

在草稿 ac 中把光标移到 c 前面。把窗口从 80 列缩到 79 列，再输入 b。预期草稿为 abc。重新拉宽，确认右栏回来后还能接着编辑。

正文中的命令片段

```text
python lab.py chat
```

## 10.3 边打字边刷新，如何避免旧结果覆盖新结果？

正文中的命令片段

```text
git -C ../cli status --porcelain
```

系统终端 · Bash

```bash
python lab.py probe delayed
python lab.py chat
```

正文中的命令片段

```text
git -C ../cli diff
```

Python 示例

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

## 10.4 实现 /worktrees history

正文中的命令片段

```text
git -C ../cli status --porcelain
```

系统终端 · Bash

```bash
git worktree remove ../cli
```

系统终端 · Bash

```bash
git worktree add ../cli cli
```

正文中的命令片段

```text
git -C ../cli status --porcelain
```

正文中的命令片段

```text
git -C ../cli status --short
```

正文中的命令片段

```text
git -C ../cli diff
```

正文中的命令片段

```text
python lab.py test all
```

正文中的命令片段

```text
python lab.py save-part
```

## 11.1 什么时候一个助手就够了？

正文中的命令片段

```text
python lab.py compare-plan
```

## 11.2 写一张任务单，启动第一个子代理

正文中的命令片段

```text
python lab.py init
```

正文中的命令片段

```text
python lab.py
```

助手中的输入

```text
/tasks add cli
/tasks run serial
/agents
/tasks
```

正文中的命令片段

```text
python check.py cli
```

正文中的命令片段

```text
git status --short
```

正文中的命令片段

```text
git rev-parse HEAD
```

正文中的命令片段

```text
git status --short
```

## 11.3 给子代理独立的上下文

Python 示例

```python
from core import ready
```

Python 示例

```python
TITLE = "Ready"
```

Python 示例

```python
def view(project):
    return ready(project)
```

正文中的命令片段

```text
python lab.py draft cli
```

正文中的命令片段

```text
python lab.py
```

正文中的命令片段

```text
/tasks add cli --draft
```

正文中的命令片段

```text
/tasks run serial
```

正文中的命令片段

```text
git diff
```

正文中的命令片段

```text
python check.py cli
```

## 11.4 从串行到并行，让两个请求排队

正文中的命令片段

```text
python lab.py probe queue
```

Python 示例

```python
import multiprocessing as mp
import os
from multiprocessing.connection import wait
```

正文中的命令片段

```text
python lab.py test all
```

正文中的命令片段

```text
python lab.py init
```

正文中的命令片段

```text
python lab.py
```

助手中的输入

```text
/tasks add cli
/tasks add board
/tasks run parallel
/tasks select board
/diff
```

正文中的命令片段

```text
/tasks select cli
```

正文中的命令片段

```text
python lab.py init
```

正文中的命令片段

```text
python lab.py
```

## 11.5 两个助手只能再调用一次模型，预算给谁？

助手中的输入

```text
/usage reserve board
/usage reserve cli
/usage
/usage unknown board
```

正文中的命令片段

```text
python lab.py init
```

正文中的命令片段

```text
python lab.py
```

## 11.6 只重做失败的任务，另一条分支会变吗？

正文中的命令片段

```text
git diff
```

正文中的命令片段

```text
python check.py cli
```

正文中的命令片段

```text
python check.py board
```

正文中的命令片段

```text
git diff
```

正文中的命令片段

```text
git diff
```

## 11.7 取消、重启与恢复两份工作

正文中的命令片段

```text
/tasks add cli --draft
```

正文中的命令片段

```text
/tasks add board --draft
```

正文中的命令片段

```text
python lab.py interrupt pair
```

正文中的命令片段

```text
/tasks run parallel
```

正文中的命令片段

```text
/tasks select cli
```

正文中的命令片段

```text
git diff
```

正文中的命令片段

```text
python lab.py
```

正文中的命令片段

```text
git commit -m "Implement view"
```

正文中的命令片段

```text
python lab.py test all
```

正文中的命令片段

```text
python lab.py save-part
```

正文中的命令片段

```text
python lab.py interrupt pair --first board
```

## 12.1 两个分支都完成了，验收哪一次提交？

系统终端 · Bash

```bash
python lab.py check-start
python lab.py init-repo --completed
```

系统终端 · Bash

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

## 12.2 看板标题对了，卡片为什么错了？

系统终端 · Bash

```bash
python check.py cli
python check.py board
python main.py ready API
python main.py board API
```

正文中的命令片段

```text
git diff -- main.py
```

正文中的命令片段

```text
git add main.py
```

正文中的命令片段

```text
git commit -m "Route selected board project"
```

## 12.3 写一道两端抄错也过不了的题

正文中的命令片段

```text
python lab.py assess
```

系统终端

```sh
cd ..
python crosscheck.py
cd start
```

系统终端

```sh
python lab.py assess
```

## 12.4 同一张工单，串行和并行怎么量？

自测 12.5 中的 compare 指在 ch12/start 运行的 `python lab.py compare`。仓库根的 compare.py 单独用于第 12.5 节的模型录制与回放。

正文中的命令片段

```text
python lab.py compare
```

正文中的命令片段

```text
python lab.py compare
```

## 12.5 让模型改两个文件，哪一份值得批准？

系统终端

```sh
python compare.py first
python compare.py replay
```

系统终端

```sh
python compare.py record-first
python compare.py record
```

正文中的命令片段

```text
python model_lab.py history
```

正文中的命令片段

```text
python lab.py demo
```

## 12.6 现场模型选了别的工具，要不要继续？

正文中的命令片段

```text
python model_lab.py check
```

正文中的命令片段

```text
python model_lab.py live
```

系统终端

```sh
python tests/test_model_lab.py
```

正文中的命令片段

```text
python lab.py test all
```

正文中的命令片段

```text
python lab.py save-part
```

## 13.1 把十二章的代码组装成一个助手

正文中的命令片段

```text
python lab.py check-start
```

正文中的命令片段

```text
python lab.py test all
```

正文中的命令片段

```text
python lab.py save-part
```

正文中的命令片段

```text
python lab.py assemble --mine
```

正文中的命令片段

```text
python lab.py assemble --reference
```

## 13.2 从源码构建 wheel，排除本地源码干扰

正文中的命令片段

```text
python lab.py build --mine
```

正文中的命令片段

```text
python lab.py install-check --mine
```

正文中的命令片段

```text
python -I -c "import edualc; print(edualc.__file__)"
```

## 13.3 拒绝错误看板，恢复后用新编号审批

以下 W2 是故意使用过期编号的负例，验收器自动执行。请勿把示例批准命令粘贴到别的会话。对照本轮实际编号检查旧请求没有写入。

正文中的命令片段

```text
python lab.py acceptance --mine
```

助手中的输入

```text
/tasks select board
/diff
/reject W2
```

助手中的输入

```text
/tasks resubmit
/diff
/approve W2
```

## 13.4 在交付目录安装通过验收的 Edualc

正文中的命令片段

```text
python lab.py select-build --mine
```

正文中的命令片段

```text
python lab.py init-repo --integrated
```

正文中的命令片段

```text
git status --short
```

正文中的命令片段

```text
git rev-parse HEAD
```

正文中的命令片段

```text
python lab.py export
```

系统终端

```text
python lab.py verify-release
python lab.py install
python lab.py handoff-check --target delivered
```

## 13.6 换样本、换目录，重新验收

系统终端

```text
python lab.py handoff-check --target delivered --profile alternate
```

## 14.1 读变更单，给两个使用者定验收条件

系统终端

```sh
python lab.py check-start
python lab.py select-build --mine
python lab.py probe stale-binding
```

系统终端

```sh
python lab.py init-repo --pair
```

正文中的命令片段

```text
git status --short --branch
```

## 14.2 在工作树外写两份候选修改

正文中的命令片段

```text
python lab.py work
```

助手中的输入

```text
/tasks add cli
/tasks add board
/tasks
/tasks run parallel
```

正文中的命令片段

```text
/tasks select cli
```

正文中的命令片段

```text
/tasks select board
```

## 14.3 从停机现场恢复，再交付一次集成修正

正文中的命令片段

```text
git diff
```

正文中的命令片段

```text
python lab.py work
```

正文中的命令片段

```text
python check.py cli
```

正文中的命令片段

```text
python check.py board
```

正文中的命令片段

```text
python main.py ready Mobile
```

正文中的命令片段

```text
python main.py board Mobile
```

## 14.4 让只拿到交付包的人换题验收

正文中的命令片段

```text
python lab.py export
```

系统终端

```sh
python lab.py verify-release
python lab.py install
python lab.py handoff-check --target delivered
```

系统终端

```sh
python lab.py handoff-check --target delivered --profile blind
```
