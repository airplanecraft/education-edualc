"""Build the curated Chinese reading sample from the same three chapters."""
import json,subprocess,shutil,tempfile
from pathlib import Path
b=Path(__file__).resolve().parents[1]
picks={'04-loop':'从 ch04/end 看一次真实的本地读取。要亲手重建循环，从 ch04/start 开始。',
       '08-edit':'从 ch08/start 复制三个独立目录。手改、单次修复和同一会话内的恢复分开做。',
       '14-project':'先按试读导读装好助手。新建练习从 ch14/start 开始，交付前不要查看 end。'}
with tempfile.TemporaryDirectory(dir=b.parent) as temp:
    draft=Path(temp)
    shutil.copytree(b/'chapters',draft/'chapters')
    shutil.copytree(b/'front',draft/'front')
    for name in ('code','cover.png','cover.zh.png','glossary.yaml','book.yaml'):
        (draft/name).symlink_to((b/name).resolve())
    front=draft/'front/zh'
    rows=['## 上册完整目录','', '| 章 | 内容 | 试读 |','|---|---|---|']
    for n,key in enumerate(json.loads((b/'book.yaml').read_text())['chapters'],1):
        path=draft/'chapters'/key/'chapter.yaml'
        data=json.loads(path.read_text())
        if key in picks:
            data['requiresNoteZh']=picks[key]
            path.write_text(json.dumps(data,ensure_ascii=False))
        rows.append(f'| {n} | {data["title"]["zh"]} | {"全文" if key in picks else ""} |')
    (front/'preface.md').write_text('\n'.join(rows)+'''

## 选一个问题开始

已经完成的任务为什么还出现在待办里？在第 4 章，模型先得拿到文件，才能解释它看到了什么。第 8 章让助手动手修改，你可以先拒绝它，再试一次批准后的撤销。第 14 章换一张工单。你交出的程序要能在别人关掉助手以后继续工作。

本书用 Python 写一个叫 Edualc 的编程助手，TaskFlow 是它维护的练习项目。上面三章都可离线动手。现场调用部分供阅读，实际发送请求前请先读全书第 2 章的费用和数据说明。
''')
    (front/'how-to-use.md').write_text('''## 取得代码

打开[英文示例仓库](https://github.com/airplanecraft/books-edualc/tree/taskflow)，确认分支为 taskflow。从 Code 菜单下载并解压 ZIP。使用 Python 3.12，以下 python 指该解释器。每换一章都从新解压的对应目录开始。start 供动手，end 供核对。

想先看效果，可以在 ch04/end 运行下面两行。script 是本地脚本，replay 取回原有录制。两者都不收费，也不能回答新的开放式问题。

```sh
python lab.py test
python -m edualc ask "Read the marker in line"
```

## 跳到毕业项目

从仓库根依次运行三行。最后一行会显示安装包的文件摘要，和 releases/SHA256SUMS 中对应的一行核对。

```sh
cd ch13/start
python -m venv run-env
python lab.py digest
```

macOS 或 Linux 用户运行下面两行。

```sh
wheel="../../releases/edualc-1.0.0-py3-none-any.whl"
./run-env/bin/python -m pip install --no-index "$wheel"
```

Windows 用户在 PowerShell 运行下面两行。

```powershell
$wheel = "..\\..\\releases\\edualc-1.0.0-py3-none-any.whl"
.\\run-env\\Scripts\\python.exe -m pip install --no-index "$wheel"
```

留在 ch13/start，执行下面的命令。

```sh
python lab.py export-install
```

第一次填安装命令中 -m 前面的解释器路径。第二次直接填 ../../releases/edualc-1.0.0-py3-none-any.whl，不带引号。保存打印的记录路径和命令路径。回到仓库根，按第 14 章操作。只使用你亲自生成的安装记录，检查代码后再批准执行。
''')
    for ext in ['pdf','epub']:
        subprocess.run(['node',b.parents[1]/'tools/src/cli.ts','build',draft,'--lang','zh','--sample',','.join(picks),'--format',ext,'--out',b/'delivery'/f'edualc-volume-1-zh-preview.{ext}'],check=True)
