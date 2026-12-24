"""Assemble the Chinese edition from the terms used by each author."""
from pathlib import Path
import json,sys
b=Path(__file__).resolve().parents[1]
ids="01-first 02-chat 03-tools 04-loop 05-cli 06-search 07-policy 08-edit 09-tests 10-rules 11-context 12-adapters 13-install 14-project".split()
limit=int(sys.argv[1])
def write(p,x):
    p.write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
meta=json.loads((b/'book.yaml').read_text())
meta.update(chapters=ids[:limit],plannedChapters=ids[limit:],chineseEpub=True)
meta["subtitle"]["zh"]="用 Python 写出 Edualc，从第一次模型调用到能接受检验的命令行助手"
meta["verified"]["version"]=f"book-v1-taskflow-ch{limit:02}"
meta["officialDocs"]=sorted(set(meta["officialDocs"]+['platform.claude.com','docs.anthropic.com','packaging.python.org','flit.pypa.io','pypi.org','build.pypa.io']))
terms=[]
for n,id in enumerate(ids[:limit]):
    c=b/'chapters'/id
    data=json.loads((c/'chapter.yaml').read_text())
    if n>=4:
        data['requires']=[ids[n-1]]
        write(c/'chapter.yaml',data)
    if (c/'terms.json').exists():
        for t in json.loads((c/'terms.json').read_text()):
            terms.append({**t,'introducedIn':id})
write(b/'glossary.yaml',terms)
write(b/'book.yaml',meta)
