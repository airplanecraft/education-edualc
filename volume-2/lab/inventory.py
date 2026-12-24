"""Write a chapter-indexed list of examples and verify inline command text."""
from pathlib import Path
import re, subprocess, sys, json
root = Path(__file__).resolve().parents[1]
pdf = root / 'delivery/edualc-volume-2-zh.pdf'
readers = {'poppler': ['pdftotext','-layout',str(pdf),'-'], 'pdfkit': [sys.argv[1],str(pdf)]}
texts = {k: subprocess.check_output(v, text=True) for k,v in readers.items()}
inventory = []
for path in sorted(root.glob('chapters/*/zh/chapter.md')):
    section = ''
    block = None
    for n,line in enumerate(path.read_text().splitlines(),1):
        if line.startswith('## '):
            section = line[3:].split()[0]
        if line.startswith('```'):
            if block is not None:
                block = None
            else:
                block = line[3:].split(' ')[0]
            continue
        if block:
            if block not in ['bash','sh','text','console','python','powershell'] or not line.strip():
                continue
            inventory.append([section,n,block,line])
        else:
            for cmd in re.findall(r'`((?:git|python3?\S*|py|source|cd|pip|echo|/\w+) [^`\n]+)`',line):
                matches = []
                for name,t in texts.items():
                    if cmd in t:
                        matches.append(name)
                    elif cmd in re.sub(r'\s+', ' ', t):
                        matches.append(name+'-wrapped')
                    else:
                        print('inspect',name,section,n,cmd)
                inventory.append([section,n,'inline',cmd,matches])
print(len(inventory), 'lines and inline commands')
Path(sys.argv[2]).write_text(json.dumps(inventory,ensure_ascii=False,indent=1)+'\n')

# Keep multiline examples intact and isolate inline commands for narrow screens.
out = ['# 从零构建编程智能体（下册） · 命令与输入速查','',
       '按小节回查书中带格式的命令和示例。每个框都要结合书中的前置步骤、当前目录和提示符使用。请逐步操作，遇到占位路径、请求号或项目路径时，先换成自己的值。含错误演示、可选安装与联网步骤。','',
       '配套代码选一种获取方式即可。直接解压 books-edualc-2.zip 可以做完全部离线实验。若要查询每章历史，在存放 Git 存档的目录运行下面的命令，目标文件夹需要尚未创建。','',
       '```sh','git clone books-edualc-2.bundle books-edualc-2','cd books-edualc-2','git tag --list "book-v2-ch*"','```','',
       '完整版本包含第 14 章题解勘误及第 12、13 章模型实验，标签为 `book-v2-ch14.2`。查看旧版可用 `git show book-v2-ch04:ch04/README.md`，当前练习文件会保留原样。','']
labels = {'bash':'系统终端 · Bash','sh':'系统终端','powershell':'PowerShell','python':'Python 示例','console':'系统终端','text':'助手中的输入','inline':'正文中的命令片段'}
lastsection = None
for section, n, kind, line, *rest in inventory:
    if section != lastsection:
        path = next(root.glob('chapters/'+section.split('.')[0].zfill(2)+'-*/zh/chapter.md'))
        heading = next(l for l in path.read_text().splitlines() if l.startswith('## '+section+' '))
        out.extend([heading,''])
        lastsection = section
        prev = -100
    if kind != 'inline' and n == prev+1 and kind == lastkind:
        out.insert(-2,line)
    else:
        out.extend([labels[kind],'','```'+(kind if kind in ('sh','bash','python','powershell') else 'text'),line,'```',''])
    prev,lastkind=n,kind


# This scale drawing illustrates the layout contract, not a captured session.
from importlib.util import spec_from_file_location, module_from_spec
spec = spec_from_file_location('panel',root/'code/ch10/end/sidebar.py')
panel = module_from_spec(spec)
spec.loader.exec_module(panel)
assert [panel.layout(n,True) for n in [79,80,100]] == [79,46,66]
lines = ['**图 10.2 的横向对照**','',
         '这是列宽示意。每格代表一列，竖线标记右栏起点，不占终端列数。请用等宽字体查看。','',
         '```text']
for width in (100,80,79):
    left = panel.layout(width,True)
    side = width-left
    lines += [f'{width} columns', ('Conversation '+str(left)).ljust(left)+('|' + f'Worktrees {side}' if side else ''), '='*left+('|'+'-'*side if side else ''), '']
lines.extend(['```','','在草稿 ac 中把光标移到 c 前面。把窗口从 80 列缩到 79 列，再输入 b。预期草稿为 abc。重新拉宽，确认右栏回来后还能接着编辑。',''])
for section, example, why in [
    ('4.4','/memory find LOGIN','切换到 API 后，用大写关键词检查检索范围。'),
    ('5.3','/skills run project:isolation','按项目来源运行技能。若做改名实验，先记下正常输出。')
]:
    pos = next(i for i,line in enumerate(out) if line.startswith('## '+section+' '))
    out[pos+2:pos+2] = [why,'','```text',example,'```','']
for section, note in [
    ('12.4','自测 12.5 中的 compare 指在 ch12/start 运行的 `python lab.py compare`。仓库根的 compare.py 单独用于第 12.5 节的模型录制与回放。'),
    ('13.3','以下 W2 是故意使用过期编号的负例，验收器自动执行。请勿把示例批准命令粘贴到别的会话。对照本轮实际编号检查旧请求没有写入。')
]:
    pos = next(i for i,line in enumerate(out) if line.startswith('## '+section+' '))
    out[pos+2:pos+2] = [note,'']
pos = next(i for i,line in enumerate(out) if line.startswith('## 10.2 '))
out[pos+2:pos+2] = lines
(root/'delivery/commands-zh.md').write_text('\n'.join(line.rstrip() for line in out))
