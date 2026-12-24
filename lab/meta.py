import json,re,sys
from pathlib import Path
book=Path(__file__).resolve().parents[1]
ids=['01-first','02-chat','03-tools','04-loop']
outline=(book/'outline.md').read_text()
terms=[]
limit=int(sys.argv[1])
for n,code in enumerate(ids,1):
    row=next(x for x in outline.split('## 4. 概念')[1].splitlines() if x.startswith(f'|{n:02}|'))
    for triple in row.split('|')[2].split('；'):
        key,en,zh=triple.split(' · ')
        terms.append(dict(id=key,en=en,zh=zh,introducedIn=code))
def write(file,data):
    (book/file).write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
write('glossary.yaml',[t for t in terms if t['introducedIn'] in ids[:limit]])
write('book.yaml',dict(slug='edualc',title=dict(zh='从零构建编程智能体（上册）',en='Building a Coding Agent from Scratch, Volume I'),subtitle=dict(zh='用 Python 写出 Edualc · 第 1–4 章试读稿',en='From One Model Call to a Working CLI'),author='Eric W',edition='2026-12',editionNumber=1,writtenOn='2026-12-22',verifiedOn='2026-12-22',license='MIT',repo='https://github.com/airplanecraft/books-edualc',repoBranch='main',officialDocs=['api-docs.deepseek.com','www.python.org','docs.python.org','github.com/SWE-agent','platform.deepseek.com'],verified=dict(framework='Edualc',version='book-v1-ch04',python='3.12.12',model='deepseek-flash',modelZh='DeepSeek（deepseek-flash，关闭思考模式），macOS。练习使用 Python 3.12.12 复验，部分输出最初用 Python 3.11.9 录制。'),chapters=ids[:limit],plannedChapters=ids[limit:]+['05-cli','06-search','07-policy','08-edit','09-tests','10-rules','11-context','12-adapters','13-install','14-project'],zhPrintFontSizePt=12.5,figureBounds='error'))
