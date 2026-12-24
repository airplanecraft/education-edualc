## 9.1 先写下你要收到哪几个编号

同事问：“我有两个都叫 Login 的任务，昨天勾掉了一个。今天搜，还会看到昨天那条吗？”你可以给他看助手改过的那一行，也可以递给他一个命令，让他亲自把两条任务交给搜索函数。这一章要做的是后者。到章末，Edualc 会向人申请一次运行许可，并回答一个很具体的问题：刚才改过的那份文件，通过了我点名要验的哪几项？

先关掉第 8 章的程序。解开一份新的配套代码，从代码包根目录进入本章起点。这里保留了上一章的助手。无需再做一遍编辑器练习。手边准备两扇窗口，一扇打开代码，一扇输入命令。命令行里开头是 python 的地方，Windows 也可以沿用前章的 py -3.12。

```sh
cd ch09/start
cd old
ls
```

在 Windows 命令提示符里用 dir 查看文件。你要找的是并排的 taskflow 和 checks 两个文件夹。前者放被测程序，后者放人写的检查。运行第一条测试前先看一眼两边：使用刚解开的新目录，只留下随包登记的源文件和任务数据。不要从你试过多次的旧项目整夹拷贝，里面可能带着编译好的 .pyc 文件。一会儿为助手接的运行器还会给每次运行分配一个新缓存目录。

打开 taskflow/tasks.json，拿纸记下三个编号。T1 的标题含 Login，状态是 done；T2 的标题也含 Login，状态是 open；T3 的标题含 Export，状态是 open。先不看搜索函数。有人输入大写 EXPORT，结果应该是什么？请把答案写成 Python 的列表。只写 T3 两个字符会漏掉返回类型，写成 1 则连编号也没留下。

打开 checks/test_search.py，在里面找清单 9.1 的两行。上一级的 class SearchTests(unittest.TestCase) 是把这些检查放在一起的类。里面的函数叫方法。每个方法开头的 self 指当前正在运行检查的实例；self.tasks 就是这组检查从 JSON 读进来的三条记录。你这一节只往已经存在的类里加方法。

```listing id=9.1 file=ch09/end/old/checks/test_search.py region=first
```

assertEqual 是一个**断言**：它要求左边算出来的值与右边给出的值相等。左边让程序真的搜索，右边的列表来自你读题得到的答案。别用第二次调用 search 来填右边：两边犯同一个错误也会相等。在纸上的答案周围画上方括号，再在编号两边补引号，和清单对一次。

```sh
python -B -m unittest discover -s checks
```

这行命令把 Python 自带的 unittest 当程序运行，discover 会到 -s 后面指定的目录里找检查。-B 表示这次运行不写字节码缓存。看输出底部的 Ran，记下后面的数字。起点有两个测试方法，一个找大写的 EXPORT，另一个找不会命中的 paper。先别把“两个都通过”发给同事。这两项都没有碰到他的 Login。

暂时把 test_open_export 改成 open_export，保留函数体和缩进，再运行同一命令。你并没有改 TaskFlow，也没有改那条断言。为什么 Ran 后面的数字少了一？发现器先找名字符合 test*.py 的文件，本例文件名是 test_search.py，再在测试类内选择名字以 test 开头的方法。本书沿用 test_ 前缀。把方法名称恢复后重跑。若两个方法都消失了，检查文件名；若只有你写的那个消失，先看它的名称和是否缩进在类内。

现在看图 9.1。按输入顺序逐行看第二列的旧搜索结果。T1 和 T2 的标题都含 Login，于是它们都进了 matches。然后按最后一列描一遍需求，T1 应在检查状态时被排除。同一次查询，旧版返回的列表与预期不同。为了让这件事下次改代码也有人看守，把纸上的区别写进测试。

```figure id=9.1 src=cases
从上向下读同一查询的两条记录。最后一行是应该交给用户的编号列表。
```

在原有类的最后一个方法下面空一行。输入下面的方法，第一个 def 与原来的 def 左边对齐，里面的语句再往右四个空格。只改 old/checks 下的文件。

```python
    def test_hide_done_login(self):
        self.assertEqual(search(self.tasks, "Login"), ["T2"])
```

在 old 里重跑发现命令。观察失败报告中列出的两个列表。按调用的顺序，左边是实际搜索的结果，右边是预期。先在任务数据里查多出的编号属于谁，再看它的状态。如果输出变成了 “Ran 2 tests” 且全部通过，检查你刚刚添加的方法有没有被发现，这次应该多一项。若提示 IndentationError，说明 Python 还没开始执行断言；先把 def 和已有方法对齐。

还有一个问题值得在写补丁前问同事：剩下两条同名待办时，应该谁在前面？这里沿用 TaskFlow 的输入顺序。不要用 T1、T2、T3 来检查排序，恰好排过的输入很难揭穿偷偷按编号排序的实现。把下面的方法也加到 old 的同一个测试类中。它会造三条临时记录。它们短暂存在于这次调用里，磁盘上的 tasks.json 没有必要改。

```python
    def test_keep_input_order(self):
        tasks = [{"id": "T9", "title": "Report", "status": "open"},
                 {"id": "T6", "title": "Report", "status": "done"},
                 {"id": "T4", "title": "Report", "status": "open"}]
        self.assertEqual(search(tasks, "report"), ["T9", "T4"])
```

先用手遮住最后一行，从上到下挑出结果再对答案。T6 卡在中间会检测状态过滤；T9 放在 T4 前面会检测输入次序；小写 report 与标题不同会检测大小写处理。不过一条断言若失败，并不会自动告诉你错的是哪条规则。对照第一次不同的位置。若返回 T9、T6、T4，先检查状态；若只有 T4、T9，先查排序；若整个列表都空了，可以先缩回只有一条 open 记录的小例子。

再次执行发现命令，然后回章根切换副本：

```sh
python -B -m unittest discover -s checks
cd ..
cd fixed
```

现在打开 fixed/checks/test_search.py，把刚才添加的两个方法原样加入相同的类。请比较两份断言，包括查询中的大小写。两边应该只有被检验的源码不同。如果从 fixed 那边打印出什么就把什么抄到预期里，这个实验便失去了作对照的一边。

```sh
python -B -m unittest discover -s checks
cd ..
```

两边的发现数都应是四。旧版通过原有两项，新加的两项失败；新版四项都通过。现在从 start 切到同章的 end，运行下面的采集程序。它每次建立一个空目录，只按登记的三个路径复制源码、任务数据和测试文件。每轮结束自动丢掉这份副本。命令结束以后仍在 end，后面的探针也从这里运行。

```sh
cd ../end
python -B probe_tests.py old
python -B probe_tests.py fixed
```

下面是两次真实运行的摘录。passed 是真正成功的用例全名。点号左边的 test_search 来自文件名，中间是类名，最右边是方法名。若另一份测试文件中也有同名方法，这三个部分仍能分清它们。

```output trace=old.json
```

```output trace=fixed.json
```

圈出两份报告里一直成功的两项。你刚做的是一次回归检查：修好新发现的错误以后，也把先前承诺过的行为重新验了一遍。把这张对照表暂时放在一边。下一节要让终端助手替你启动同一个检查。

## 9.2 为什么运行测试要再批准一次？

站在助手这一边看，上一章的编辑许可只授权写入一份看过差异的文件。你刚才手工输入的 unittest 命令还做了另一件事：Python 导入测试模块时，模块里的代码会真的执行。即便测试名清清楚楚写着 search，单看名字也不能知道文件会做什么。先读随包的检查和它导入的源码，包括刚改过的那部分。以下入口只用于自己可审读的练习。固定一个命令并不会把陌生代码隔离在电脑之外。

助手已经占着一个 Python 进程，等你下一条输入。它可以另外启动一个 Python 程序去做测试。前一个叫父进程，后一个叫**子进程**。父进程可以告诉子进程从哪个目录启动、带哪些参数，还可以在等得太久时停止它。图 9.2 的两端各有一件无法托给对方的事：右端要真的执行断言，左端要独立决定证据够不够。模型在对话中写了一段长得像测试输出的文字，两端的工作就都还没发生。

```figure id=9.2 src=process
按行读一次运行。左边保留人的运行许可，右边执行审过的检查，结果回到左边核对。
```

在 ch09/end 打开 edualc/runner.py，找到 verify 里以 command 开头的赋值。把它读作一张清单，每一格传一个参数。第一格 sys.executable 是正在运行助手的 Python 解释器路径。用它就不会因 terminal 的 PATH 里还有另一份 Python 而启动错版本。下一格是 -B，再下面的 -X 和 pycache_prefix=… 指定一个刚建好的空缓存目录。最后才是固定的 check_worker.py 和父程序给本轮分配的报告路径、编号与版本。

父程序不让模型在这一行追加命令。它把参数列表直接交给 subprocess.Popen，cwd 指向正在审的练习根。这个根里应当紧挨着放 checks 和业务源码目录。运行器保留系统启动所需的少量环境变量，再为子 Python 设置缓存位置和禁止写字节码的环境项。读者若从另一扇窗口手工进入 old 运行，一样要先进入含 checks 的那一层。若失败写的是找不到模块，先读报错中的路径；还没导入搜索函数，就谈不上它的过滤逻辑错了。

为什么除了 -B 还要指定缓存目录？设想你先编译过一份正确程序，随后把 == 改成 !=，二者长度一样。如果还把文件的修改时间设回原样，按时间和大小检查的旧字节码可能仍像是有效的。-B 阻止写下新缓存；本次解释器还要从一个全新的缓存树开始查找，才能保证看见刚改的源码。在 end 里运行这个单项回归：

```sh
python -B -m unittest test_runner.VerificationTests.test_same_size_and_timestamp
```

注意两个层次的“通过”。里面的检查运行错误源码，必须失败；外面这项测试确认运行器抓住了错误，所以它自己应通过。如果你把“内层失败”当成“运行器坏了”，请回到 test_runner.py，读 assertFalse 那行到底要求什么为假。

现在比较两种停止。搜索函数返回了错的编号，测试执行到了 assertEqual，报告应记下来实际值与预期值不同。另一次，测试文件里有一个还没结束的等待，根本没有走到断言。此时等候时间用完只能说明证据还没收齐。运行下面这条，在看输出前预测 passed 列表。

```sh
python -B probe_tests.py timeout
```

```output trace=timeout.json
```

这次实录里的负退出码来自录制系统结束子进程的方式。换操作系统时先认 status 的 timeout。不要拿这项运行去判某个具体编号的断言失败；它没有交回完整报告。你可以在 probe_tests.py 里找 mode 为 timeout 的分支，只改等待时间，在自己的副本上再观察一次。

时间以外还要限制输出。请打开 edualc/capture.py，找到 output.extend。子程序可能在失败前反复打印同一行；如果先把全部内容读到内存、最后才截取，等到截取时已经保存了全部内容。这里每次只搬一小块，用尚可接收的字节数计算保留多少。只有记录清楚输出超过上限，才能解释为什么没有完整报告。完整性和输出的长短是两件事：输出被截去时不能把留下的前几行当成功。

```sh
python -B -m unittest test_runner.VerificationTests.test_bounds
```

上述单项包含两次运行：第一次等待太久，第二次在很短的时间内打印太多。读检查的两行 assertEqual。若你在本机只看见一个点，那是外层一个测试方法完成了，两次内部运行各有自己的停止原因。试着不用 Python 专有名词向同事说清楚两种下一步：哪次要找没结束的等待，哪次要找反复打印的地方？

### 用相同的四个检查比较两次现场提案

上一章那份提案依赖一个叫 done 的键。在我审阅过的临时副本里，我保留四个检查，只把 search.py 换成第一次返回的源码。运行后，导出和无匹配两项通过，另外两项失败。第一项失败告诉我，已完成的 T1 还在。第二项失败把同样的问题放大到三张同名卡片。

我又从原始 search.py 开始，给同一个模型补了一条能区分两种实现的例子。这次没有沿用前一次问答。比较两次输入时要注意，这条提示同时用到了状态和返回值，实验没有单独测出哪一个词起了作用。

```sh
python -m edualc --learn --live
```

如需亲试，请在新的 ch09/end 副本里确认测试代码和待发内容。下面是我在学习终端给的第二个任务。现场调用收费。若只想比较两份结果，直接往下读。

```text
/suggest Test failure: T1 done and T2 open, expected [T2] but got [T1,T2]. Keep only open matches in input order.
/diff
```

这一次返回的函数在标题匹配之前多了两行。

```python
if task.get("status") != "open":
    continue
```

遇到已完成项，continue 直接进入下一次循环，当前编号永远走不到 append。我审阅后把第二份候选单独放进另一份相同的测试目录。以下是两次手跑检查各自最后一行的实录。

| 候选 | 同一组四项检查的最后一行 |
|---|---|
| 只给功能要求 | FAILED (failures=2) |
| 另给一组输入与期望 | OK |

第二个版本也删掉了文件里的标记注释。四项检查并没有一项要求保留这行注释，第二次请求也没再提这件事。如果你仍要用它演示第 4 章的读文件实验，就应该拒绝这份提案，请助手只改判断条件。测试回答了列在清单里的问题。剩下的要求，需要你在审阅时指出来。

如果你的现场结果不同，先在 /diff 里核对实际字段，拒绝时输入 /reject。决定采用才输入 /approve，然后分别输入 /verify 和 /approve-tests。输入 /evidence 看本次通过了哪些检查，离开时输入 /exit。下面回到随书的离线练习，这次要处理一种更容易被忽略的失败。

## 9.3 把一次失败退给助手

回到第 8 章的写入问题。假设助手在差异里提出：先按状态过滤，然后把 matches 改成 len(matches) 返回。T2 是唯一待办时它确实会说“一条”。但提出需求的同事要点开 T2，而屏幕上只剩 1。先不替它写第二个补丁，让同一组检查裁决第一份提案。在 ch09/end 运行：

```sh
python -B probe_tests.py count
```

```output trace=count.json
```

看看 no_match 为什么也缺了。空列表 [] 与整数 0 都能用在表示“这里没有东西”的判断里，却不能替对方交给需要列表的调用者。若只挑一个最短的反例告诉助手，可以告诉它：任务表里有一条待办 Export，输入 EXPORT，预期 ["T3"]，实际返回 1。要求它解释应在哪个文件保留匹配编号；不要同时放开修改断言的权限。

现在用自己的副本修一次。先另解一份全新的第 9 章练习，从 old 取已登记的源码和检查；留下 fixed 只供比对。如果是你手写的练习，保留含四个方法的测试文件。下面在一份新的 end 目录做，临时目录 practice 原先不应存在。用 Python 在章根创建它，先复制清单里的业务源码与检查，再把随包助手的 Python 模块装入这份练习。这个小动作使后面每次批准的对象都有确定的起点。

```sh
python
```

```python
from pathlib import Path
from shutil import copyfile
root = Path("practice")
root.mkdir()
for name in ("taskflow/main.py", "taskflow/search.py",
             "taskflow/tasks.json", "checks/test_search.py"):
    path = root / name
    path.parent.mkdir(exist_ok=True)
    copyfile(Path("old") / name, path)

(root / "edualc").mkdir()
for module in Path("edualc").glob("*.py"):
    copyfile(module, root / "edualc" / module.name)

exit()
```

先让自己见证一次失败。返回章根后仍保留这份 practice，后面的证据实验也指向它。

```sh
cd practice
python -B -m unittest discover -s checks
cd ..
```

打开 practice/taskflow/main.py，沿 demo 的 search.search 找到它导入的同目录模块。在第 8 章的差异审批里，对照自己这份文件：只允许过滤条件加上 status 为 open，保留 matches.append 和 return matches。若差异还修改了检查，或只返回数量，把该提案退回，请它另交一份差异。人批准一份具体差异后，再申请运行验证；写入许可不能当作运行许可。先把审查意见写在纸上，暂时保留 practice 里的旧版；本节末尾你会在同一终端批准它、再将两轮证据并排核对。

测试程序能运行完，是否就够了？在 ch09/end 的终端收起输出，先做一道选择：如果检查文件夹为空，程序还能以退出码零结束吗？答案取决于是谁把测试结果换算成退出码。输入：

```sh
python -B probe_tests.py empty
```

```output trace=empty.json
```

实录的第一行是 Python 自带的 discover 命令。当前录制版本在零项情形退出 5。第二行是短短的另一个程序：它调用 TextTestRunner().run 执行了一个空套件，然后从脚本末尾自然返回；它没有把零项或返回对象映射成非零退出码。最后几行来自随书的运行入口。这三种观测不能任挑一种充当保证。读者的交付条件应该直接包含一条：真正运行的项数大于零。即便退出码换了，空目录依然交不出必测编号。

换一种更像成功的记录。在看下面的实录前，先用笔写下猜想：只有一个方法，名字正确，上方却标了 @unittest.skip，Ran 会是几？成功列表里会有它吗？

```sh
python -B probe_tests.py skip
```

```output trace=skip.json
```

数量竟然是一，退出码是零。请再读 passed 和 missing。跳过的方法占一个被调度的位置，但没有成功执行断言。把 missing 这一行发给维护者，他就知道要恢复哪个方法；只给他退出码，他很难找到该检查哪儿。若检查有意在某个平台跳过，就需要重新商定该平台上怎样获得相应证据。模型不能因为看见一个 skip 就自行把编号从人的必测清单里划掉。

谁负责填 passed？打开 edualc/check_worker.py，看 Observations 的 addSuccess。unittest 在某项真的成功时把 test 对象交给这个方法。它先保留父类原有的行为，再把 test.id() 追加进列表。失败、导入错误、跳过各走别的回调，没有机会凭自己的名字挤进成功列表。发现到某个文件、知道里面有一个方法、真正执行并通过这个方法，这三件事在此分别有证据。

测试跑完后，子程序把观察到的内容写到本轮临时报告，写完才替换最终文件名。父程序在练习目录外等这一份报告。它保存自己分配的运行编号，读到记录后再对编号和文件版本。没有写完的临时文件不能当结果。文件版本由相对路径和内容共同算出：同一目录下只要检查或源码改了一行，父程序重新计算就能发现差异。时间戳碰巧一样并不使两份不同内容相同。

见清单 9.2。请在纸上分成两栏，左栏写“这份报告属于谁”，右栏写“它证实了什么”。run_id、version 落入左栏；status、code、count、clean、failed 和 passed 落入右栏。required 是这次交付前由人点名的完整编号集合。至少一项才有可核对的要求。若集合为空，任何集合都能包含它，所以开头必须另外检查。

```listing id=9.2 file=ch09/end/edualc/runner.py region=gate
```

回到 ch09/end，进入刚建立的 practice，在里面启动学习终端。下面每个斜杠命令都是给已经打开的学习终端的输入。选择 script 是为了让不同读者看到同一份候选差异；这一步无需模型账户。

```sh
cd practice
python -B -m edualc --learn
```

先让助手在原题上跑一次。批准前核对该目录里的 checks/test_search.py 和 taskflow/search.py。报告里的 count 应是四，failed 里应能找到你在旧版手跑时失败的两个名字。

```text
/model script
/verify
/approve-tests
/search
Keep only open matches in input order
/diff
```

终端停在差异预览。用手指从上至下找到添加 status 条件的那一行，下面应仍然追加任务编号。如果和你看到的不一致，输入 /reject。核对无误才继续输入下面三行。先只批准编辑，立刻查看证据。文件变了，上一轮结果仍显示 HOLD；要验证新文件，必须再发起一次请求。

```text
/approve
/evidence
/verify
```

再读一次将被运行的文件。输入 /approve-tests，最后输入 /evidence。把 required、passed、missing 三项抄到纸上。请具体写出两项新出现的成功编号。这样同事可以核对他昨天勾掉的任务是否在检查里，而不必猜一串数字是什么意思。每次重跑分配的 run 都不同。如果要把前后两次结果留给同事，请在退出前分别复制两次 /evidence 的输出。

```text
/approve-tests
/evidence
/exit
```

在系统命令行输入 cd ..，回到包含 practice 的章根。

现在用下面这段本地调用检查刚改的 practice，同时保留最近的两份报告。它接到同样的命令处理函数，只把练习根和人指定的四个编号填明确。回到系统命令行，从 ch09/end 输入 python，逐行运行。第一行 /verify 的输出提醒人先读检查；拿掉 /approve-tests，程序便没有本轮观察结果。

```python
from edualc.runner import handle
from test_runner import REQUIRED
state = {"root": "practice", "required": REQUIRED}
print(handle("/verify", state))
print(handle("/approve-tests", state))
print(handle("/evidence", state))
```

现在做一个能分辨旧报告的实验。先将最近的报告存下来，批准第二轮测试，让两次运行使用完全相同的文件。再把旧报告放回 state，保留父程序掌握的第二轮运行编号。请预测报告还会不会显示 PASS，然后执行：

```python
previous = state["report"]
print(handle("/verify", state))
print(handle("/approve-tests", state))
current = state["report"]
state["report"] = previous
print(handle("/evidence", state))
```

检查结论应变为 HOLD。此处特意没改文件，圈出清单 9.2 中唯一能分清这两个报告的条件。然后把当前报告放回原位，保持运行编号不动，只在文件末尾补一个空行。再查证据：

```python
from pathlib import Path
state["report"] = current
file = Path("practice/taskflow/search.py")
with file.open("a", encoding="utf-8") as stream:
    stream.write("\n")

print(handle("/evidence", state))
exit()
```

这次业务行为应当没变，但人准备交付的是另一份内容。上一轮实际验证过的字节与这份文件有差异。重新审批并运行，才能对这个版本说“通过”。反过来，只凭文件相同也不能给另一轮补发成功记录。这便是本章的**测试证据**：谁批准了对哪一份文件做哪一轮检查，它实际通过的编号是否包括原先约定的每一项。

```callout kind=pitfall
检查数够多也可能缺了唯一重要的用例。把 test_hide_done_login 改名，再加一个无关的 test，数量可以保持原值。拿完整编号对成功集合做包含检查，才能发现那项承诺丢了。
```

轮到你从空白检查开始。选两条同名记录，在纸上写出状态和输入顺序；两条都应有任务编号，其中一条已完成。再添加一个不同标题作干扰。查询中混用大小写。让同伴只看你写的预期，猜哪种错误程序仍可能碰巧通过。若他指出“返回第一个同名项”也能过，把已完成项挪到第一位，再问他一次。

保留你亲自得到的旧版失败记录、差异、批准后的版本以及新版报告。若断言只比较条数，请再加一个长度相同但编号错误的预期，确认它会被拒绝。用测试学到的这层区别问助手下一件事：“如果明天这个目录的用户只要数量，现有四项通过还能代表新要求吗？”第 10 章会把目录自己的约定交给助手读。先完成图 9.3 的口头复验：遮住最后一列，从空目录、跳过和超时三个不同起点各说一句下一步。再换个次序，别靠背顺序作答。

```figure id=9.3 src=cheat-sheet
先确认本轮有完整报告，再核对文件版本、运行编号和必测项。读到停止原因时，说出该查看的文件或方法。
```
