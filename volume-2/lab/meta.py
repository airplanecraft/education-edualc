"""Prepare a Chinese working copy. Only include authored chapters."""
import json
import pathlib
import platform
import sys
book=pathlib.Path(__file__).resolve().parents[1]
ids="01-first 02-config 03-sessions 04-memory 05-skills 06-hooks 07-mcp 08-plugins 09-worktrees 10-sidebar 11-workers 12-evals 13-package 14-capstone".split()
n=int(sys.argv[1])
assert 0<n<=len(ids)
meta=json.loads((book.parent/'taskflow/book.yaml').read_text())
meta.update(verifiedOn="2026-12-23",slug='edualc-2',title={'zh':'从零构建编程智能体（下册）','en':'Building a Coding Agent from Scratch, Volume II'},
 subtitle={'zh':'用 Python 实现记忆、工具与多代理协作','en':'Memory, Tools, and Parallel Agents'},
 repo='https://github.com/airplanecraft/books-edualc-2',repoBranch='main',chapters=ids[:n],plannedChapters=ids[n:],
 verified={'framework':'Edualc','version':'book-v2-ch14.2' if n==14 else f'book-v2-ch{n:02}','python':platform.python_version(),'model':'qwen3:4b (Ollama), offline scripts and DeepSeek replay','modelZh':'本地脚本、Ollama 本地模型 qwen3:4b 与已有 DeepSeek 记录回放。本轮未进行新的在线推理。'})
def write(name,data):
    (book/name).write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
write('book.yaml',meta)
terms=[]
for key in ids[:n]:
    terms.extend(json.loads((book/'chapters'/key/'terms.json').read_text()))
write('glossary.yaml',terms)
