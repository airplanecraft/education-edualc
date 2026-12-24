"""Offer three standalone chapters with the full table of contents."""
from pathlib import Path
import tempfile,sys,json,subprocess,shutil
b=Path(__file__).resolve().parents[1]
picks={'04-memory':'从 ch04/end 的 demo 4.1 和 4.2 开始。稍后回到 start 自己补函数。',
       '11-workers':'用 ch11/end 启动第一组任务。第一次写自己的调度程序时换到 ch11/start。',
       '12-evals':'直接从 ch12/start 的两个已提交分支开始。可在 ch12/end 先运行 python lab.py demo。'}
with tempfile.TemporaryDirectory(dir=b.parent) as temp:
    draft=Path(temp)
    shutil.copytree(b/'chapters',draft/'chapters')
    shutil.copytree(b/'front',draft/'front')
    for name in ('code','cover.png','cover.zh.png','glossary.yaml','book.yaml'):
        (draft/name).symlink_to((b/name).resolve())
    front=draft/'front/zh'
    rows=['## 下册完整目录','', '|章|内容|试读|','|---|---|---|']
    for n,key in enumerate(json.loads((b/'book.yaml').read_text())['chapters'],1):
        path=draft/'chapters'/key/'chapter.yaml'
        data=json.loads(path.read_text())
        if key in picks:
            data['requiresNoteZh']=picks[key]
            path.write_text(json.dumps(data,ensure_ascii=False))
        rows.append(f'|{n}|{data["title"]["zh"]}|{"全文" if key in picks else ""}|')
    (front/'preface.md').write_text('\n'.join(rows)+'\n')
    (front/'how-to-use.md').write_text('''



## 星期一的两份答案

同事查 API 项目，把终端和看板各截了一张图。两份分支测试全过了。你能在十秒内想出下一步该查的地方吗？

|用户输入|终端可开工|看板可开工|看板等待|
|---|---|---|---|
|API|T8、T9|T5|T8 等 T5|

先猜哪一步可能拿错项目，再翻到第 12 章。想知道两份答案从哪里来，先读第 11 章。想让助手记住同事的上一次纠正，可以从第 4 章开始。三章都能独立动手。

## 第一次打开配套代码

Edualc 是你要写的编程助手，TaskFlow 是交给它修改的工单程序。请保留整份[英文配套代码](https://github.com/airplanecraft/books-edualc-2)，本地版从随书代码开始。先找到 ch04、ch11 和 ch12。每章的 start 留着要补的函数，end 用来试运行或核对。试读无需保存个人模块或调用收费服务。只运行你信任的代码。

在终端确认 Python 是 3.12，再进入对应章的目录检查起点。第 11、12 章也要检查 Git 版本。

```sh
python --version
python lab.py check-start
git --version
```

练习脚本为临时仓库设置本地提交身份，不改你的全局设置。每次创建项目都打印新路径。如果想重来，请保留旧项目，在新的目录按本章入口重做。

## 看懂两张编号相同的卡

Web 的 T8 等 T5，API 的 T8 已可开工。先选项目，再看任务。ready 返回可开工编号，waiting 返回任务和前置任务的编号对。按优先级从小到大排，同级保留输入顺序。没有任务时终端打印 EMPTY，看板两栏为空。若不认识项目名，应当报错。

第 11 章里，main 是整合目录，cli 和 board 是同级的两个 Git 工作目录。保持助手窗口打开，在另一个终端进入打印的那棵树。用 `git status --short` 看本地修改，`git log -1 --oneline` 看当前提交。分别在 cli 运行 `python check.py cli`、在 board 运行 `python check.py board`，核对内容。提交前用 `git diff` 看变化，在各自目录分别运行 `git add cli_view.py` 和 `git add board_view.py`，然后分别提交。

```sh
git commit -m "Implement view"
```

第 12 章另给一套完成分支，无需搬运这些目录。

## 在助手和终端间切换

斜杠命令只在助手提示符下输入。批准时用刚读到的新编号，写入与测试各批一次。恢复时先比对文件：仍是旧版且提议仍待处理才重提，已拒绝的动作到此结束，已是候选版就重请测试，两边都不像就停下来找人核对。路径即使相同，也要重查工作目录有没有被移除重建。历史只记录实际观察到的变化。

第 12 章的两轮模型改稿可以断网回放。重录用本机模型，另选 DeepSeek 才会向外发送数据并产生费用。做完第 4 章的离线请求、第 11 章的双任务和第 12 章的三项目检查，即可独立验证这三个问题。
''')
    plain=(front/"how-to-use.md").read_text().lstrip()
    for ext in sys.argv[1:] or ['pdf','epub']:
        guide=front/'how-to-use.md'
        guide.write_text(('<style media="print">#how-to-use p { text-align: start; }p code:not(pre code) { white-space: nowrap; } body.zh p:has(code) { text-align: start; } p code wbr { display: none; }</style>\n\n' if ext=='pdf' else '')+plain)
        subprocess.run(['node',b.parents[1]/'tools/src/cli.ts','build',draft,'--lang','zh','--sample',','.join(picks),'--format',ext,'--out',b/'delivery'/f'edualc-volume-2-zh-preview.{ext}'],check=True)
