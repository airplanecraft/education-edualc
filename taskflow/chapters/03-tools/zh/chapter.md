## 3.1 让一个固定名字读到桌上的文件

上一章，你问了两次 TaskFlow 搜索的问题。助手提到了 tags，可你还没有把实现给它看。回到第 1 章的例子：搜索 login 时，已完成的 T1（Login timeout）和未完成的 T2（Login button）都出现了，本应只留下 T2。究竟是哪一行让 T1 混了进来？先拿到一条比解释更容易核对的证据：让本地函数读出源文件，你在编辑器里一行一行对。

打开配套代码的 `ch03/start`。在这里按第 2 章的办法配置网关。练习读取文件的部分可以完全离线完成。先从这个目录运行下面两行，留意第二行显示的当前目录末尾应是 `ch03/start`。切到别处后，相同的相对路径会指向不同位置。

```bash
python lab.py check-start
python -c "from pathlib import Path; print(Path.cwd())"
```

如果你从这里开始，起点已经备好第 2 章的聊天程序。沿用自己作品的读者，请并排打开两章 start 下的 `edualc/chat.py`。只把第 2 章的 make_payload、read_reply 和 reply 三个函数换入第 3 章的同名位置。保留顶部导入、其他函数和文件末尾的入口，再跑一次 `python lab.py check-start`。这次检查会给 reply 一份本地答复，看它能否取出正文。

想知道三个函数怎样配合？暂时把 `def read_reply` 改成 `def read_reply_old`，保留 reply 中的调用。保存，再跑检查。顺着报错找出程序仍在找哪个名字。恢复原名并重新检查，看到 Ready 再继续。

打开 `taskflow/search.py`，找到 `matches.append(task["id"])`。往上一行看，程序只检查标题里有没有查询词。两条标题都含有 Login，所以两条任务的编号都会被收进结果。我们今天要把包含这行代码的文字交给助手，因此无需运行这份程序。启动 Python 交互解释器，每输一行按一次回车。

```python
from pathlib import Path
source = Path("taskflow/search.py").read_text(encoding="utf-8")
print(source, end="")
```

`Path` 把引号里的名字表示成路径，`read_text` 才打开这份文件并按 UTF-8 解码。这里的 `end=""` 让 print 沿用文件自己的换行。试一次 `print(repr(source))`：你现在可以指认末行之后的换行符。后面即使文字被包进字典、屏幕把换行显示为反斜杠和 n，文件内容也没有变。

只改上面的路径，把文件名换成 `taskflow/missing.py`。重做读取，沿异常信息向下找到 `FileNotFoundError`。这一次变量 source 里可能还留着刚才的值，重新打印它会产生一种错觉，好像第二次也成功了。请把读取与成功返回放进同一个函数，让失败走另一条路。退出解释器，打开 `edualc/tools.py`。

起始文件已经导入 Path 和 json，请保留这两行，把清单 3.1 加在它们下面。

```listing id=3.1 file=ch03/end/edualc/tools.py region=read
```

以后每次修改模块，都用 `exit()` 退出旧解释器，再从章根（能看到 lab.py 的 start 目录）运行 `python`。这样就不会用到上一次导入的旧函数。试着读一次：

```python
from edualc.tools import read_line
print(read_line("line"), end="")
```

现在试 `read_line("taskflow/search.py")`。你给的字符串确实是磁盘上的文件名，函数仍会拒绝它。调用者和本地执行者各做一个决定：调用者可以选已知的键，本地代码决定这个键对应的具体文件。将来即使文件搬了家，也只需更新本地登记。

```figure id=3.1 src=read
沿 line 找到本地固定路径。把手指停在读取动作上，分别往下找成功与缺件时的返回值。
```

对照图 3.1，把手指放在右侧的固定路径上。在函数内部暂时把常量改成刚才不存在的文件名。重新启动解释器，重新导入 read_line，再传入合法的 line，对照两种错误文本。第一个错误发生在碰磁盘以前，第二个发生在真正尝试打开之后。再把名字改回来。用这种办法你可以检查缺件分支，无须删除练习文件。空文件是第三种情况：成功读取零个字符。若把缺件也表示成空字符串，上层便无从判断究竟发生了哪件事。

## 3.2 给模型一份可以请求的工具说明

刚才的 Python 函数只在本机存在。第 2 章送出的 messages 里没有它的名字，模型也看不到桌面。把清单 3.2 的 TOOLS 加在自己 tools.py 的导入之后、函数之前。比较声明和本地函数定义中的 read_line：一处是声明写给模型看的名字，另一处是本地函数的名字。它们并不会因为拼写相同便自动接通，下一节我们亲手接线。

清单 3.2 可以整个复制到模块顶层。

```listing id=3.2 file=ch03/end/edualc/tools.py region=declaration
```

这份**工具声明（Tool declaration）**说明「可以请求哪个动作，需要提供什么」。从内往外读：唯一可选的键值是字符串 line；它要放在名叫 key 的字段里；这个字段必填；别的字段不接受。外层用列表，因为同一次请求将来可以介绍多个工具。展开上述字典，你找不到 `matches.append(task["id"])`。把声明发出去，传走的是说明，文件仍留在本地。

打开自己的 edualc/chat.py，保留文件开头的导入和 build_messages。用清单 3.3 整段替换 make_payload，然后保存。

```listing id=3.3 file=ch03/end/edualc/chat.py region=payload
```

退出旧解释器，在章根重新启动 Python。在解释器里用假模型名比较请求形状即可，无需调用账户。输入下面几行，先猜最后两个判断的真假。空列表对应旧聊天；非空列表要求模型在回答时考虑这项工具。

```python
from edualc.chat import build_messages, make_payload
from edualc.tools import TOOLS
messages = build_messages("Read line to explain the search bug")
plain = make_payload("offline", messages, [])
offered = make_payload("offline", messages, TOOLS)
print("tools" in plain, "tools" in offered)
print(plain["messages"] == offered["messages"])
```

过去 read_reply 取出助手消息后，只把 content 交给界面。现在设想助手已经请求读取，本轮没有写一句解释。若仍只把正文送回去，这个请求会在 Python 程序里消失。拿两份手写字典练习分支。下面两份是教学输入，可以改写；真正的交换用章末的录制核对。

```python
text = {"role": "assistant", "content": "Which tasks do you mean?"}
request = {
    "id": "practice-A", "type": "function",
    "function": {"name": "read_line", "arguments": '{"key":"line"}'},
}
action = {"role": "assistant", "content": None, "tool_calls": [request]}
```

沿图 3.2 分别跟踪两份消息。对 text 调 `text.get("tool_calls", [])`，会得到给定的默认空列表。对 action 做同样的事会拿到一项请求。取 `action["tool_calls"][0]["function"]["arguments"]`，看看它的类型：虽然屏幕上有花括号，外层仍然是字符串。配套的 execute 用 json.loads 把它转成 Python 字典。第 12 章再拆两种表示之间的转换。

```figure id=3.2 src=message
先找工具请求，再判断有无正文。没有正文的请求仍需执行校验；两处都空的异常消息无法继续。
```

用清单 3.4 替换原 read_reply，并在它下方加入 text_only。先保存文件。

```listing id=3.4 file=ch03/end/edualc/chat.py region=parse
```

read_reply 先查工具请求，否则只接受至少有一个非空白字符的字符串。重新启动解释器，重新输入上面的 text、request 和 action 三个定义，再用下面的信封测试两种回应。

```python
from edualc.chat import read_reply
for example in [text, action]:
    response = {"choices": [{"message": example}]}
    assert read_reply(response) == example
```

在最后一行按回车后，再按一次回车提交整个 for 循环。没有报错就表示两种消息都通过了检查。输入 `exit()` 返回系统终端。

旧聊天还要把第一轮的实际正文塞进第二轮历史。若塞入整条字典，content 会从字符串变成嵌套对象。用清单 3.5 替换 reply，让工具列表一路传到请求体。

```listing id=3.5 file=ch03/end/edualc/chat.py region=reply
```

接着用清单 3.6 替换从 dialogue 开始到文件末尾的代码。两次打印前都经过 text_only，旧入口传空工具列表。

```listing id=3.6 file=ch03/end/edualc/chat.py region=dialogue
```

执行 `python -m edualc.chat --replay`，按第 2 章同样的两问输入，检查第二份请求里的历史。回放要求问题与录制逐字相同。

## 3.3 校验请求，在本机生成同号回单

让我们把 action 中的请求真的交给本地函数。在终端输入 `python`，先导入 read_line，再试三行。字典的值没有括号，因此 Python 把函数本身存起来。下一行只是取出它，到 print 这行，Python 才执行读取。

```python
from edualc.tools import read_line
registry = {"read_line": read_line}
handler = registry["read_line"]
print(handler("line"), end="")
```

模型提供了一个字符串名字，我们只能允许它选择已经登记的函数。再看参数：声明展示了格式，但收到的文字仍可能损坏、缺字段或夹带多余字段。**参数校验（Argument validation）**在执行前检查这次实际收到的值。从清单 3.7 的 execute 开头往下读，手指停在调用 handler 的地方。把名字改成未知值、把 arguments 改成一个单独的左花括号、再把它改成字符串 `'{}'`。三次分别会在哪一行提前返回？名字未知时连参数都不用解码；坏 JSON 在解码时截住；空对象虽然解码成功，但字段集合与要求不同。

清单 3.7 给出了这一步的完整实现。

```listing id=3.7 file=ch03/end/edualc/tools.py region=execute
```

输入 `exit()`，将 execute 追加到 tools.py。确认顶部已有 `import json`，保存后重开 Python。重新输入 3.2 节的 request 字典，试一份合法请求和一份多给了字段的副本。

```python
from edualc.tools import execute
print(execute(request))
extra = dict(request["function"], arguments='{"key":"line","limit":20}')
print(execute(dict(request, function=extra)))
```

第一份应打印源码，第二份应报告只接受一个名为 key 的参数。原来的 request 保持不变。函数最后调用 read_line，固定键检查仍由实际拥有文件的函数完成。一个陌生键即使通过了 JSON 解码和字段检查，也无法到达 read_text。忽略意料之外的字段很方便，但调用者会以为文件已经按要求截断。这里直接说明错误。

一组请求常常有相同名字。即使两个请求连参数都一模一样，它们仍是两次独立的提议。**调用标识（Call ID）**由模型响应给出，程序把原值从请求的 id 抄入结果的 tool_call_id。我们没有给这两个字段重新起号。回单还需要 role 为 tool 和具体的 content。如果文件缺失，仍以同号回单报告错误，否则下一轮助手不知道哪件事没有办成。



先只操作两份不同内容的练习回单，故意让 B 放在前面。下面的 by_id 以回单编号为索引，而最后的循环按请求顺序输出。执行前，用纸盖住第二行，想一想仅仅把第一份回单配给第一份请求会发生什么。

```python
results = [
    {"tool_call_id": "B", "content": "rules text"},
    {"tool_call_id": "A", "content": "line source"},
]
by_id = {row["tool_call_id"]: row for row in results}
for wanted in ["A", "B"]:
    print(wanted, by_id[wanted]["content"])
```

在循环末尾多按一次回车，看到 A 对应源码、B 对应规则，再用 `exit()` 退出。清单 3.8 让程序在读文件之前就检查编号。集合 set 只记不同的值。例如 `len(set(["A", "A"]))` 等于 1，和请求总数 2 对不上。

```listing id=3.8 file=ch03/end/edualc/tools.py region=dispatch
```

如果两份回单都写 A，第二份会覆盖第一份。缺号时连索引也建不起来。配套 dispatch 把工作分两遍：第一遍只看编号，将已经见过的编号存入集合 seen；遇到空号或重复号就让整组停下来。整组检查通过，第二遍才对每项请求调用 execute。把 dispatch 放进自己的 tools.py，保存后重新启动解释器，重新输入 3.2 节的 text、request 和 action，再键入以下离线练习：

```python
from edualc.tools import dispatch
print(dispatch([request]))
broken = dict(request, id="")
dispatch([request, broken])
```

最后一行应在读第一份文件以前报错。区分两类失败：整组无法配对时，程序无法给出可靠的回单；编号都有效但其中一项的参数有错，仍可以按编号如实报告这一项失败。输入 `exit()` 回到终端，再执行 `python lab.py test`。检查脚本把 read_text 暂换为一个记录调用次数的替身，再送入错名、坏参数和重复编号。即使有人把文件读取提到字段校验之前，表面上仍能返回同一条错误，它也会因为读取次数不为零而发现这个变化。

可以亲手数一遍。再启动 Python，输入下面几行。在 with 代码块最后多按一次回车。patch 暂时代替了实际读盘操作，离开这个缩进块后便恢复原函数。先猜计数，再把空对象改成合法的参数重试。你应当能解释为什么一次是零，另一次是一。

```python
from unittest.mock import patch
from edualc.tools import execute
fn = {"name": "read_line", "arguments": "{}"}
with patch("pathlib.Path.read_text", return_value="sample") as read:
    print(execute({"function": fn}))
    print(read.call_count)
```

第二次把 fn 里的 `"{}"` 改成 `'{"key":"line"}'`，重新执行整个 with 块。最后用 `exit()` 退出。

### 只走到第一份回单

打开起始目录已经提供的 `edualc/__main__.py`。Python 运行 `-m edualc` 时就进入这里。这里的 probe 接受两条路径：现场路径用问题构造 messages，调用 reply 并传入 TOOLS；回放路径从 probe.json 的 response 取同一形状的助手消息。后半段共用代码，先显示消息，找 tool_calls，调用 dispatch，并打印每份工具回单。保留这个入口，检查 dispatch 后的最后一行：此处停在打印，没有再调用 reply。

```bash
python lab.py demo
python -m edualc probe --replay
```

下面是本书用真实响应离线执行得到的记录。响应正文是空字符串。对照请求的 id 和工具消息的 tool_call_id，检查两串编号是否完全相同。

```output trace=probe.json
```

第一条展开保存的交换。找请求体里的 tools，再到响应里找 id。第二条拿录制的助手消息在你此刻的目录执行，所以今天的文件内容决定今天的回单。可以在练习副本的 search.py 末尾另起一行加英文注释，再回放一次。模型响应里原有的参数和编号保持原样，本地回单的文字却带上了你的注释。删掉注释，恢复本章的源文件。

现场运行前按 2.3 配置自己的环境，并检查网关展示的请求体。确认这一笔模型调用后，程序会显示它这次实际提出的请求或回答。试读时也可只走上面的回放。

```bash
python -m edualc probe --live "Read line to explain the search bug"
```

如果模型只给文字，界面会明确显示本次没有读取文件。即使它猜中了漏查状态的原因，也只能说明它作出了这一回答。若出现工具请求，把 id 抄到纸上，在输出的工具回单中找同一个编号，最后到编辑器逐行核对 search.py：文件开头的说明、函数定义、返回语句以及换行都会随读取进入回单。现在能确认文件已被本地程序读取。模型能否引用这次读取的文字，还需要把回单送回去，这正是第 4 章接手的位置。

```callout kind=pitfall
看到返回正文中的 search 不足以证明发生了读取。请先在助手的 tool_calls 中找编号，再在回单中找工具实际返回的那一行源码。
```

### 同一批里面，一项能读，另一项不能读

有人给你两张取件单。第一张没填柜号，第二张填得很清楚。你会把两张都退回，还是把第二件拿出来，给第一张附上缺项说明？先看看第 3 章给本机程序留了多大的决定权。

在 ch03/end 打开 Python。我们用一个小函数做两张格式相同的单子。下面是手工构造的请求，不需要密钥。函数末尾留一个空行，让 Python 知道这一块输入完了。

```python
from edualc.tools import dispatch
def make(key, raw):
    return {"id": key, "type": "function",
            "function": {"name": "read_line", "arguments": raw}}

a = make("desk-a", "{}")
b = make("desk-b", '{"key":"line"}')
```

先把两个编号写在纸上。用笔在每个编号后画一格，标上你预期的第一行文字。注意第一张虽然有一对花括号，花括号里面却没说要取什么。接着运行下面这段，最后也要多按一次回车。

```python
for row in dispatch([a, b]):
    print(row["tool_call_id"], row["content"].splitlines()[0])

```

我在本机读到两行。第二行开头的三个引号属于源文件中的说明文字。

```text
desk-a Error: expected exactly one argument named key.
desk-b """Return matching task IDs.
```

把最后一行 Python 拆开看。row 是此刻手里的回单，content 是它的正文，splitlines() 把一大段文字按换行拆开。只取第一个位置，就能让完整源码和一句报错排在同一张窄表里。程序仍然取回了整个文件。屏幕上只展示一行，是我们在最后打印时做的选择。

再来一次，把列表里的先后顺序换掉。你要用什么办法认出哪张单子缺了柜号？如果你写的是“第一行有错”，现在就得重新写。如果你记的是 desk-a，在两张单子里找这个名字就够了。接着把 a 的参数也改成合法的那串文字。现在两条正文连第一行都相同。看正文猜编号已经行不通了。

最后试一个更难的情况。你要让两个请求使用同一个编号，参数全都合法。先不用运行，顺着 dispatch 找到第一次可能打开文件的语句。在到达它之前，程序已经看过几个编号？

```python
other = make("desk-b", '{"key":"line"}')
dispatch([b, other])
```

这次解释器会把你带到一条抛出 ValueError 的语句。先读报错的最后一行，再找出上一段中负责检查 seen 的位置。第一张单子被记进集合，第二张在同一个集合里找到了自己的名字。到这里还在检查单子，下面那段取文件的代码一次都没走到。重复编号和空参数看上去都像“填错了一格”，处理范围却不同。

你可以用这件事检查自己的实现。假如你把前后两遍合成一遍，每检查完一张就立刻取件，那么看到第二个重复编号时，第一张已经发生了什么？这次只是读了一次练习文件，屏幕上可能连这次读取都没显示。换一个使用场景，假如工具会向打印机送出一页纸，之后报错也收不回那张纸了。

也有人主张只要有一个参数出错，就整组都不执行。这样的约定可以成立，只是它会改变上面第一轮的结果。拿着你现在的两条记录去问调用方，它需要知道第二项究竟是“成功读取”“没有尝试”，还是“读取失败”。这三个答案会让调用方做出不同的下一步决定。下一章你写的程序就要接过这个决定。先输入 exit() 离开当前解释器。

### 同样没有正文，下一步会一样吗

离开这一节之前，给三张纸分别写上“助手没有回答”“工具没有读到”“工具读到了空文件”。把这几张纸放到你刚画过的请求旁边。第一张要先查看助手有没有提取文件的要求。第二张去找工具自己的报错。第三张要看被读取的文件原本有多大。看起来都是没有拿到有用的文字，接下来负责查找的人却可能完全不同。

可以在临时副本验证最后一种情况。另存原文后，把 search.py 的副本清空，保留文件名。在 ch03/end 的这个副本里重新启动 Python，只导入 read_line，打印 repr(read_line("line"))。一对紧挨着的引号表示读到了空字符串。此刻再用上一段的办法取 splitlines() 的第一个元素，你会遇到新的问题：空列表根本没有第一个位置。先用 if 判断有没有行，再决定显示第一行还是给读者一个空文件提示。完成后恢复原文，输入 exit() 回到终端，再切回 ch03/start。

## 3.4 小结与速查

见图 3.3。沿上半页判断谁能打开文件，再到下半页按编号找回单。发生故障时只动这里列出的对应步骤。

```figure id=3.3 src=cheat-sheet
一次读取的速查卡。先核对声明、参数和整组编号，再执行本地读取。
```

下面的扩展练习请另复制一份已经通过测试的目录，排除 .env 和本地记录。把两张回单颠倒时，记得让两份内容有所不同。读同一个文件两次，即使程序配错了编号，屏幕上的文字也可能看不出差别。

合上完成版，从章根重跑旧聊天回放、单轮工具回放和本地测试。带去下一章的是可以返回整条助手消息的 reply、声明 TOOLS、以及已经核对编号的 dispatch。第 4 章起点已经在 taskflow/search.py 里加了一行供你查找的标记，保留新文件，别用旧副本覆盖它。切换练习目录时按第 2 章办法重新配置环境，凭据留在本机。
