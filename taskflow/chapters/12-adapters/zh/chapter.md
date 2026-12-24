## 12.1 换一种请求格式，文件还会读两遍吗？

你已经能问 Edualc 为什么任务搜索漏掉了状态。现在有人想换一家模型厂商，同样问这个问题。先在纸上划掉必须重做的部分：找练习文件，检查读取权限，数成功打开的次数，决定是否发送回单。划到哪里了？这些动作都发生在你的电脑上。厂商需要知道工具叫什么、能收什么参数，却用不着知道你的程序在哪一行打开文件。

本章的动手目录是配套仓库中的 ch12/start，对照成品在 ch12/end。以下命令从配套仓库根目录开始，Windows 如一直用 py -3.12，就用它替换 python。

```sh
cd ch12/start
python lab.py check-start
```

准备两张纸，一张写发送，另一张写接收。从第 3 章抄来让模型读取搜索函数的问题，再抄下第 4 章 read_line 的声明。看 edualc/probe.json 的 request 和 response 两个成员。前者记下我们送过什么，后者记下来的是第一次请求的回应。不要把回单写进第一次请求。此时本地的函数还没收到动作。

先在这个目录输入 python。拿到解释器提示符后，把下面几行逐行输入。外层的单引号是给 Python 的，内层双引号属于 JSON 文本。先猜能不能从第二行的 wire 直接按键名取到 line，再试：

```python
import json
wire = '{"key":"line"}'
args = json.loads(wire)
print(type(wire).__name__, type(args).__name__)
print(args["key"])
print(json.loads(json.dumps(args)) == args)
```

最后一句比较的是再次读入后得到的对象。一个 JSON 字符串可以含空格，也可以不含。若拿 dumps 的结果与最初的 wire 逐字比较，一次普通排版差异就可能被误判为换了文件。保留对对象的比较。另起一行输入 json.loads('{"key":}')。右边缺值，解释器读不到一个完整对象，异常名为 JSONDecodeError。再试 json.loads('[]')。这次没有语法错误，得到的却是列表。工具要求带 key 的对象，所以仍然不能交给 read_line。

用 exit() 回到终端。把循环想成填写两种申请单的人：它可以按同一张便签记录“读取 line”，寄出前才照收件人的样式填表。这只能帮助你理解字段转换。真实的转换还要处理一次回复里同时出现的正文和动作，以及根本没收全的回复；把字段改个名字并不足够。沿图 12.1 用手指走完两轮，在真正发生文件读取的位置停一次。

```figure id=12.1 src=path
第一轮取回动作，第二轮送出执行结果。文件由本地循环读取。
```

这里的**厂商适配器**是一对放在循环和传输函数之间的转换函数。encode 把模型名、历史和工具声明组装成某家接口接受的请求。decode 把那家接口的回复取回成循环熟悉的助手消息。只换同一接口下的模型名时，通常只要改档案。换成另一种消息格式时，才需要另一对转换函数。计算费用、发送网络请求仍由网关负责；写完转换还没有联系任何模型。

打开 edualc/protocols.py，起点已给出完整函数。对照清单 12.1，试着重写 encode_deep 和 decode_deep。我们的内部消息本来就沿用了 DeepSeek 的形状，所以出站历史可以直接放入 messages。刻意关掉思考模式，使示例沿用前面录制的对话格式。没有工具就省略 tools。入站时外层还有 choices，循环只要其中的一条助手消息。若结束原因表示截断，这段代码先报错。半个参数字符串无法可靠地执行。

```listing id=12.1 file=ch12/end/edualc/protocols.py region=deepseek
```

做一次不读磁盘里的搜索源码的检查。保存后重新启动 Python。下面只打开录制文件，取出第一次回应。观察两行打印：第一行看厂商为何结束这一轮，第二行看模型想调用哪个函数。即使两者都正确，也要经过第 3 章的分派器才会出现工具回单。

```python
import json
from pathlib import Path
from edualc.protocols import decode_deep
sample = json.loads(Path("edualc/probe.json").read_text())
choice = sample["response"]["choices"][0]
print(choice["finish_reason"])
action = decode_deep(sample["response"])["tool_calls"][0]
print(action["function"]["name"], action["function"]["arguments"])
```

试着把 choices 换成只有一条文本消息的列表。保留 finish_reason，写 stop，在 message 的 content 中写一句建议。再把新对象交给 decode_deep。没有 tool_calls 时，循环沿第 4 章的文字分支退出，不应凭着建议中的“读取”两个汉字去打开文件。退出解释器。原始样本留着，下面还要对照它的编号。

## 12.2 同一份回单在另一家叫什么？

看图 12.2，先遮住下半部。左边的动作参数装在 function.arguments 字符串里；右边在 tool_use 块的 input 中直接放对象。把两张纸都写成“读取 line”。接着揭开下半部，分别填入动作编号。你现在有四处字段，却只有一次动作和一份回单。调用的 id 可以由厂商分配，适配器必须原样带回来。

```figure id=12.2 src=blocks
同一列上下配对。回单上的编号来自上方动作，不取函数名。
```

假定模型还说了“我来查看”。这句话与动作在同一次回复中。DeepSeek 把正文和 tool_calls 分开放；Anthropic 在同一条 assistant 消息的 content 列表中放 text 和 tool_use 两个块。下一条回单则放进 user 消息的 tool_result 块。这里的 user 表示向模型交来材料的一侧，程序并没有让读者手打一遍文件。

照清单 12.2 写 blocks。它只处理一条内部消息，返回角色和块列表。对普通用户问题也做同一件事：给正文包一层 text。若没有正文，就让 parts 从空列表开始，不造出一个空文本块。工具结果有自己专用的分支，要在尝试取普通正文之前处理。

```listing id=12.2 file=ch12/end/edualc/protocols.py region=history
```

在解释器试一个你自己起的编号。注意这里在构造回单，不会读文件。下次复验原来的命令时，仍应由分派器返回真实的文件内容。

```python
from edualc.protocols import blocks
receipt = dict(role="tool", tool_call_id="paper-7", content="example")
role, parts = blocks(receipt)
print(role, parts[0]["type"], parts[0]["tool_use_id"])
```

纸上再写一个同名的读取动作，编号改成 paper-8。假设两份结果到手的次序反了，你凭什么知道谁属于谁？两次调用的函数名完全相同。配对凭据只有编号。若动作缺号，整组必须在分派器处退回，连前一份合法请求也不能先读。不要在适配器里临时编一个号：下一轮会带回厂商从未见过的标识。

清单 12.3 把单条转换接成一个请求。system 在最外层，不能当作 Messages 的普通历史角色。两份工具回单连续出现时，把它们都放进同一条 user 消息。工具声明也要转换，参数的约束从 parameters 移到 input_schema。最后倒过来读 decode_other：它一块块读回复，把 input 转为内部动作要求的 JSON 文本，保留每块的 id，收集普通正文。这个示例支持文本、工具动作和工具结果；遇到其他块类型会停下来。

```listing id=12.3 file=ch12/end/edualc/protocols.py region=anthropic
```

不妨把清单拆成两步写。先只填普通消息，手写一个 system 和一个 user，看生成的字典顶层有没有 system，messages 里是否只剩下一项。接着补历史中的动作和结果。若请求在第二轮才出错，先找第二轮新增的两条消息。首轮成功只能说明问题、声明及系统说明能组装；它并没有检验过如何带回回单。

把上一轮的材料亲手装一次。保存改动，用 exit() 退出旧解释器。重新启动 Python，以下各段连续在同一个解释器里输入。这里使用手写的动作和回单，故意用纸上的编号，这样无论厂商的录制后来换成哪一份，你都知道应该找谁：

```python
from edualc.protocols import encode_other
from edualc.tools import TOOLS
messages = [
    dict(role="system", content="Inspect only the exercise."),
    dict(role="user", content="Read line."),
]
first = encode_other("offline-sample", messages, TOOLS)
print(first["system"])
print([item["role"] for item in first["messages"]])
print(first["tools"][0]["input_schema"]["required"])
```

第一行打印单独的系统说明。第二行如果还有 system，回到 for 循环去看处理系统说明后的 continue。第三行穿过 tools 列表、第一项、输入格式和必填项；它来自 read_line 的声明。它告诉模型提供哪个参数，却没有告诉模型搜索程序写了什么。别把读到工具声明算作读取项目文件。

接着造一条既带正文、又带动作的助手消息。先保留正文；等两轮都走通之后再删掉，看看动作块在列表中的位置发生什么变化。

```python
action = dict(id="paper-7", type="function", function={
    "name": "read_line", "arguments": '{"key":"line"}',
})
messages.append(dict(role="assistant", content="Reading.", tool_calls=[action]))
messages.append(dict(role="tool", tool_call_id="paper-7",
                     content="sample result"))
second = encode_other("offline-sample", messages, TOOLS)
for item in second["messages"]:
    print(item["role"], [part["type"] for part in item["content"]])

```

解释器里最后的空行结束 for 的缩进块。按输出画三行，每行左栏写角色，右栏按顺序写内容块。现在去掉中间那条消息里的正文，再编码一次。原来要到第二块才找到的 tool_use 现在排在第一块。这个小变化足以说明为什么解码时要按 type 逐块读，不能约定“第二块总是动作”。

最后单独试一段未收全的回应。把下面两行分开输入，第二行会停在异常。让调用方看见失败，比悄悄返回一条空正文容易定位。

```python
from edualc.protocols import decode_other
decode_other(dict(stop_reason="max_tokens", content=[]))
```

再将结束原因换为 end_turn，将 content 换为含有一个 text 块的列表。先只调用 decode_other，看返回值；再问自己此时能不能从这一个字典知道文件被成功打开过。开文件的动作发生在循环，任何解码函数都数不到。用 exit() 离开解释器。

这里还有两个容易混在一起的“结束”。stop_reason 为 tool_use 表示模型本次先停下来等工具，整个任务尚未完成。end_turn 允许你去检查正文；若循环此前从未实际读文件，即便正文很像结论，仍要标为 unverified。遇到截断也不该把缺了一半的句子当作完成。协议值由厂商规定，任务是否有证据则由应用判断。两种协议的字段可在官方说明对照。[Anthropic 工具调用](https://platform.claude.com/docs/en/agents-and-tools/tool-use/handle-tool-calls) · [DeepSeek 工具调用](https://api-docs.deepseek.com/guides/tool_calls/)

## 12.3 选择目的地之后，再拿对应的凭据

在纸上写下两个主机名。假如你先创建一份带 DeepSeek 凭据的请求头，换厂商时只替换请求地址，会把什么交给第二家？先选档案，再从档案里取主机名、读取哪个凭据、用哪一对转换函数。图 12.3 把这几步画在一起。练习中传给传输函数的两个值都是你起的假名字。

```figure id=12.3 src=boundary
两组档案各找自己的主机和凭据。切换命令本身不发送问题。
```

清单 12.4 的 adapter 返回 reply。对外它仍然收 messages 和 tools，正好交给第 4 章的 run。闭包记住这次选的档案和传输函数。用不同协议时换 reply 即可。若任务要求工具而档案仅支持文字，这里给本地文字建议，不调用传输，也不假装核实过文件。

```listing id=12.4 file=ch12/end/edualc/providers.py region=profiles
```

打开清单 12.5 看这次传输的材料。DeepSeek 第一轮从 probe.json 读取先前现场录下的动作；第二轮的简短确认是人工样本。另一种协议的两轮都是人工样本，按协议构造，便于你随意改号。两者都经过同一份循环，真正打开 taskflow/search.py。读文件的次数由读取成功后的回调给出。人工样本的正文只说收到了回单，不能证明某个现场模型能正确诊断搜索问题。

```listing id=12.5 file=ch12/end/edualc/providers.py region=fixture
```

从章目录运行下面两条。第一条并排观察两次任务，第二条单独检查坏参数、缺号和仅文字档案。若你先想对照成品，另开终端，从仓库根目录进入 ch12/end。确保那里也能找到 taskflow/search.py。

```sh
python lab.py demo
python test_providers.py
```

```output trace=demo.json
```

先只读 reads。一次代表这趟任务真的打开过文件一次；它没有说只发出一次回复。第一次回来的是动作，第二次才得到说明文字。再读下面的结果，每个点是一项本地检查。想知道通过的是哪一项，运行 python -m unittest -v test_providers。

```output trace=check.json
```

想弄清某个失败来自哪一层，可以在自己的副本里把人工样本的 sample-1 改成空串。保留工具名称和参数不动，重跑 `python lab.py demo`。other 的读取次数应该降到零，定位时先查动作的 id。恢复编号后，再把参数中的 line 改为未登记的文件键。此时分派器有能力出具有编号的错误回单，计数仍为零；这和缺号时整组拒绝是两个不同的观察结果。恢复原样，重新运行 python lab.py test。

现在试第 5 章的命令。保持离线默认配置，运行 python -m edualc --learn，先输入 /model 记下当前档案，再输入 /model other，最后再查一次 /model。没有启用第二家时，原选择应保留。这次实验的验收是没有转发旧问题、没有切换到不可用的档案。不要把程序能读取人工样本当作开通了第二个账号。

随书终端没有实现第二家厂商的现场切换。代码里写着 ANTHROPIC_API_KEY 的地方只用这个字符串索引练习传入的假凭据字典。它不从环境取值。你可以完成上面的拒绝试验和两种协议的离线测试，无须开通账号或修改环境文件。

### 只看第二次请求，能找回第一次动作吗？

在章目录打开终端，输入 python。我们暂时把传输函数换成一位记录员：它收到请求时留一份副本，再把原件交给书里的人工样本。这样你能在任务结束以后，重新打开第一轮的信封。直接把请求放进列表，有时只能看到对话结束时的历史。循环向同一个列表追加回单，早先保存的引用也能看见新成员。用 deepcopy 在收件时记下一份独立的内容。

```python
from copy import deepcopy
from edualc.providers import adapter, fixture
from edualc.loop import run
sent = []
sample = fixture("other")
def capture(host, key, body):
    sent.append(deepcopy(body))
    return sample(host, key, body)

reply = adapter("other", "offline-sample",
                {"ANTHROPIC_API_KEY": "paper"}, capture)
result = run("Read the search function.", reply, event=lambda row: None)
```

定义函数后敲一个空行。先不要打印整个 sent。拿纸画三列，分别写轮次、最后一条消息的角色、最后一块的类型。猜一下两行的角色是否相同。再输入下面的循环，结尾留一个空行：

```python
for number, body in enumerate(sent, 1):
    last = body["messages"][-1]
    print(number, last["role"], last["content"][-1]["type"])

```

为什么只看角色分不出两轮？第一轮由用户提出问题，第二轮则由程序交回文件内容。两者都是从应用送往模型的材料。第二轮最后一块标明它是工具结果，这才把它与读者新输入的一句话区分开来。现在给第二行画一支向前的箭头，指向同一份请求里的上一条助手消息。沿箭头走，你应当能从结果找回促成这次读取的动作。

```python
history = sent[1]["messages"]
action = history[-2]["content"][-1]
receipt = history[-1]["content"][-1]
print(action["type"], receipt["type"])
print(action["id"] == receipt["tool_use_id"])
print(result[2])
```

这组检查刻意取了三个不同位置的证据。类型告诉你动作与回单各在哪里。编号相等说明它们说的是同一件事。成功读取次数则来自本地执行。单凭编号相同不能证明文件真的存在：分派器遇到未登记的文件键，也可以给那次调用发一张带正确编号的错误回单。单凭文件打开成功同样不能证明结果送达；若你拒绝发送，循环会停在确认处。

趁着解释器还开着，保留已经录下的两份请求，把第二份取出来再做一份副本。只改副本里的回单编号，重新做纸上的配对题。留心下面几行没有调用 reply 或 run，所以不会再次打开文件，也不会增加传输次数。

```python
changed = deepcopy(history)
changed[-1]["content"][-1]["tool_use_id"] = "paper-mismatch"
print(changed[-2]["content"][-1]["id"] ==
      changed[-1]["content"][-1]["tool_use_id"])
print(action["id"] == receipt["tool_use_id"])
print(len(sent))
```

把这两次编号比较并排写下。若原件也跟着变了，先查你是取了副本，还是给原来那份列表起了第二个名字。这项实验是检查已经装好的请求。它没有让厂商收到错号，更没有测量现场服务会如何报错。终端里两条回复都来自你刚刚选定的样本函数。

最后用纸重建第一轮。盖住第二轮的请求，只看第一轮携带的系统说明、问题和工具声明。试着指出将要出现的动作编号。你找不到它，因为编号由回复给出。反过来只看第二轮的回单，又能找到哪个文件键？回单给你编号和内容，文件键仍要回到助手动作的输入里查。把这两处都圈出来，再将程序切回原来的传输函数，就知道调试时至少该保留哪两条相邻消息了。输入 exit() 离开解释器。

接下来把相同的观察方法移到另一种协议。重开解释器，重新输入记录员那段程序，只改三处：把样本函数和适配器的档案都设为 deepseek，把假字典的键换成 DEEPSEEK_API_KEY。字典里的值仍写 paper。保留那句原问题，这样两次实验要求的是同一项工作。先运行到得到 result 为止。不要照抄上一次访问内容块的下标；这回你手里的请求已经换了格式。

打开第二次请求的 messages，先只列出每条消息的角色。圈出末尾的 tool，再到它前面的助手消息里查 tool_calls。先把回单里的 tool_call_id 抄到左栏，再把动作里的 id 抄到右栏。现在用笔划掉两边都出现的部分。长编号可能只在最后几位不同，自己目测以后仍要用相等比较来核对。若看到的是自己编的 paper-7，就查当前解释器是否还留着前一项练习里的变量。

最后把两张观察表横着排。标出哪一列可以直接比较，例如成功读取次数；再标出哪些值只在各自的对话中有意义，例如厂商分配的动作编号。两种协议之间的编号完全不同也可以通过实验。需要相等的是同一次对话里请求与回单的编号。如果把两家厂商的编号拿来相互比较，测试会把两次正确配对误判成失败。

### 合上书，重建两份回单

取一张白纸，先写两个动作的名称和各自编号，再故意反过来放回单。按动作顺序查回编号，不能用函数名称做字典键。给一个重复编号，再给一个完全没出现过的编号。判断它们会在“配对”还是“读取”时停止。自己写完再看 solutions/ch12_ex1.py，实际读取次数则用同一个循环观察。

换一个条件：给两个档案各写一个不同的假凭据，只传入手写字典。让捕获函数记下目的地和它拿到的那个假值。倒过来调用两个档案，再查列表顺序。若两个值都一样，这道练习即使传错也发现不了。成品见 solutions/ch12_ex2.py。真实凭据不进入断言和输出。从配套仓库根目录运行：

```sh
python solutions/ch12_ex1.py
python solutions/ch12_ex2.py
python -m unittest discover -s tests -p test_ch12_solutions.py
```

第一题里有两次同名调用，各有自己的编号，真正的读取发生两次。将回单倒序、按号重排、编码为第一种格式、再编码为第二种格式，这四步都不应让读取计数增加。对照程序把两种格式的编号各打印成一列，最后才打印读取次数。这里的两次与 demo 中每趟一次对应不同的输入，不能拿任一数值硬填进循环。

第二题的输出应有两个不同主机、两个不同的假值。再做一次负向检查：在自己的副本里故意把第二组配置所登记的凭据名改成第一组的名字。预测哪项断言会先失败。改回后重新运行最后一行；如果测试一直通过，检查自己改的是测试实际导入的哪份代码。参考答案加载的是 ch12/end。

图 12.4 可以遮住末行重讲一遍。尤其要分清“本次回复完成”“文件已读”“账号能用”三件事，各自在不同地方取证。下一章会把代码装进一个干净的环境，检验离开源码目录后 Python 是否还能找到这些模块。

```figure id=12.4 src=cheat-sheet
选档案、收动作、送回单、查证据。每格找一个可以单独检查的值。
```
