from pathlib import Path
import re,hashlib,json
p=Path('books/edualc/outline.md')
s=p.read_text()
rows=[line.split('|')[1:-1] for line in s.splitlines() if line.startswith(('|基础|','|核心|','|进阶|'))]
assert len(rows)==14
art=s.split('## 6. 配图')[1]
ids=[]; figures=0; sections=0
for i,row in enumerate(rows,1):
 part,num,title,deliver,dep,terms,code,pages=row
 assert int(num)==i and code=='ch'+num
 ids.append(code)
 assert all(0<int(x)<i for x in re.findall(r'\d+',dep))
 assert len(terms.split('/'))<=5
 assert f'### 第 {i} 章　{title}' in s
 seg=s.split(f'### 第 {i} 章　')[1].split('### 第 ')[0].split('## 4. 概念')[0]
 assert '自己做' in seg and '换条件' in seg
 secs=[int(t) for t in re.findall(r'^\*\*'+str(i)+r'\.(\d+)\*\*',seg,re.M)]
 assert secs and secs==list(range(1,len(secs)+1)),secs
 sections+=len(secs)
 line=next(x for x in art.splitlines() if x.startswith('|'+num+'|'))
 graphs=[int(x) for x in re.findall(str(i)+r'\.(\d+) ',line.split('|')[2])]
 assert graphs==list(range(1,len(graphs)+1)) and '速查卡' in line
 figures+=len(graphs)
assert 'undefined' not in s
assert figures==46
assert sum(int(x[-1]) for x in rows)==260
print(hashlib.sha256(p.read_bytes()).hexdigest())
print(len(ids),'chapters',sections,'main sections incl. electives',figures,'figures incl. cards',260,'pages budget')
print(','.join(ids))
for a,b in [('## 4. 概念阶梯','### 4a.'),('## 5. 配套实现','**版本与交接'),('## 6. 配图','### 6a.')]:
 table=s.split(a)[1].split(b)[0]
 assert re.findall(r'^\|(\d\d)\|',table,re.M)==[k[2:] for k in ids]
for num in range(1,15):
 label=f'{num:02}'
 assert f'|{label}|ch{label}/' in s
 assert s.count(f'### 第 {num} 章　')==1
 assert len(re.findall(rf'^\*\*{num}\.\d+\*\*',s,re.M))>=3
docs={k:(p.parent/(k+'.md')).read_text() for k in ['outline','outline-brief','PRD','ARCHITECTURE','ROADMAP','UI-DESIGN']}
for name,doc in docs.items():
 for target in re.findall(r'\]\(([^)]+\.md)\)',doc):assert (p.parent/target).is_file(),target
 assert not re.search(r'第 (?:1[5-9]|2[01]) 章|ch(?:1[5-9]|2[01])\b|/(?:resume|fork|worktrees|sidebar|compare)\b|21 chapters|506–518',doc),name
route=[x.split('|')[1:-1] for x in docs['ROADMAP'].splitlines() if re.match(r'^\|\d\d\|',x)]
reqs={x for x in re.findall(r'^\|(P\d\d)\|',docs['PRD'],re.M)}
assert reqs=={x[2] for x in route} and len(reqs)==6
for r,rr in zip(rows,route,strict=True):
 n,tag,req,product,file,task,pages=rr
 assert n==r[1] and tag=='book-v1-taskflow-ch'+n and r[3]==product and r[-1]==pages
 assert f'|{n}|{file}|{task}|' in s
 assert f'**{int(n)}　{r[2]}**　{pages} 页' in docs['outline-brief']
assert re.findall(r'^\|(\d+)\|',s.split('### 6a.')[1],re.M)==['4','8','14']
assert '14 chapters' in s and '46 张' in s
assert sum(int(x[-1]) for x in rows)+12+6+18+4==300 and 300+20==320
for k in ('outline','outline-brief','ROADMAP'):assert '320 页' in docs[k]
for n,items in {1:['为什么选 DeepSeek'],2:['DEEPSEEK_API_KEY','check-config','gateway.send','--live','第一答和追问'],3:['probe --live','同号结果'],4:['ask --live','回传'],5:['/model alt'],8:['/undo','新建'],9:['/verify','/evidence'],10:['/clear','第一组'],12:['Anthropic','/model other'],13:['--wheel','edualc --version'],14:['today(items)','edualc --live','/verify','EMPTY']}.items():
 seg=s.split(f'### 第 {n} 章　')[1].split('### 第 ')[0].split('## 4. 概念')[0]
 for item in items:assert item in seg,(n,item)
print('14 tags, 6 requirements, chapter dependencies, CLI milestones, local links, full contents + 4/8/14 sample OK')
print('Planned PDF: 260 body + 40 front/back = 300; headroom 20; cap 320; not a rendered page count')
for n,tag,req,product,file,task,pages in route:
 assert file.startswith(f'ch{n}/') and '.py' in file,n
 assert f'|{n}|{file}|{task}|' in s.split('## 5. 配套实现')[1].split('## 6. 配图')[0]
assert 'chat.py、gateway.py' in route[1][4]
for k in ('outline','ARCHITECTURE','UI-DESIGN'):assert '下一问只带此前完整问答' in docs[k]
print('Files checked against code table only; stop-and-ask handoff present')
task=s.split('**14.2**')[1].split('#### 作答后另页给出的提示与解析')[0]
assert '**自己做**' in task and '**换条件**' in task
for answer in ('edualc --live','/verify','/permissions','python main.py','/diff'):assert answer not in task
assert '偷换成固定答复须失败' in route[1][5]
assert sum(int(x[-1]) for x in rows[:4])==80
assert sum(int(x[-1]) for x in rows[:9])==173
print('Blind task before hints; first 4/9/14 chapters budgeted at cumulative 80/173/260 pages')
vol=(p.parent/'volume-2/outline.md').read_text()
brief=(p.parent/'volume-2/outline-brief.md').read_text()
rows=re.findall(r'^\|(\d\d)\|([^|]+)\|([^|]+)\|[^|]+\|(\d+)\|',vol,re.M)
assert len(rows)==12 and sum(int(r[3]) for r in rows)==240
for i,(n,title,pre,pg) in enumerate(rows,1):
 assert int(n)==i and f'**{i}　{title}**　{pg} 页' in brief
 assert all(0<int(x)<i for x in re.findall(r'\d+',pre))
 sec=vol.split(f'### 第 {i} 章　{title}')[1].split('### 第 ')[0]
 for j in range(1,4):
  assert f'**{i}.{j} P' in sec
  assert (f'图 {i}.{j}' if j<3 else f'速查卡 {i}.{j}') in sec
 assert '**自己做**' in sec and '**换条件**' in sec
for file in [*p.parent.glob('*.md'),*p.parent.glob('volume-2/*.md')]:
 for link in re.findall(r'\]\(([^)]+\.md)\)',file.read_text()):
  assert (file.parent/link).is_file(),(file,link)
assert not re.search('候补|候诊|waitlist|ticket|desk/',s+vol)
print('Volume II: 12 chapters, 36 sections, 36 diagrams, 240 + 40 = 280 pages. Link checks passed.')
