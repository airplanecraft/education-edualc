from pathlib import Path
import re,hashlib,json
p=Path('books/edualc/outline.md')
s=p.read_text()
rows=[line.split('|')[1:-1] for line in s.splitlines() if line.startswith(('|基础|','|核心|','|进阶|'))]
assert len(rows)==21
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
assert figures==74
assert sum(int(x[-1]) for x in rows)==464
print(hashlib.sha256(p.read_bytes()).hexdigest())
print(len(ids),'chapters',sections,'main sections incl. electives',figures,'figures incl. cards',464,'pages budget')
print(','.join(ids))
for a,b in [('## 4. 概念阶梯','### 4a.'),('## 5. 配套实现','**版本与交接'),('## 6. 配图','### 6a.')]:
 table=s.split(a)[1].split(b)[0]
 assert re.findall(r'^\|(\d\d)\|',table,re.M)==[k[2:] for k in ids]
for num in range(1,22):
 label=f'{num:02}'
 assert f'|{label}|ch{label}/' in s
 assert s.count(f'### 第 {num} 章　')==1
 assert len(re.findall(rf'^\*\*{num}\.\d+\*\*',s,re.M))>=3
caption=s.split('### 6a.')[1]
assert re.findall(r'^\|(\d+)\|',caption,re.M)==['5','8','12']
assert '506–518' in caption and '21 chapters' in s
print('terms, snapshots, art, preview, cover and page totals OK')
root=p.parent
files={n:(root/(n+'.md')).read_text() for n in ('outline','PRD','ARCHITECTURE','UI-DESIGN','ROADMAP','outline-brief')}
for n,doc in files.items():
 for target in re.findall(r'\]\(([^)]+\.md)\)',doc):
  assert (root/target).is_file(),(n,target)
route=[line.split('|')[1:-1] for line in files['ROADMAP'].splitlines() if re.match(r'^\|\d\d\|',line)]
requirements={r:set() for r in re.findall(r'^\|(P\d\d)\|',files['PRD'],re.M)}
assert len(requirements)==9
for row,entry in zip(rows,route,strict=True):
 n,tag,reqs,goal,mod,check=entry
 assert n==row[1] and tag=='book-v1-ch'+n and row[3]==goal and check
 assert f'|{n}|ch{n}/{mod}|' in s
 assert f'**{int(n)}　{row[2]}**　{row[7]} 页' in files['outline-brief']
 for r in reqs.split('、'):requirements[r].add(int(n))
for r,coverage in requirements.items():
 span=next(line.split('|')[-2] for line in files['PRD'].splitlines() if line.startswith('|'+r+'|'))
 given=set()
 for part in span.split('、'):
  nums=list(map(int,part.split('–')))
  given.update(range(nums[0],nums[-1]+1))
 assert given==coverage,(r,given,coverage)
tabs='Worktrees Agents Tasks Files Diff Context Usage History'.split()
for tab in tabs:
 assert f'|{tab}|/sidebar {tab.lower()}|' in files['UI-DESIGN']
 for k in ['outline','PRD','ARCHITECTURE']:assert tab.lower() in files[k].lower(),(k,tab)
for token in ('--tui','/worktrees history','3 秒'):
 for k in ('outline','UI-DESIGN','ARCHITECTURE'):assert token in files[k],(k,token)
print('21 planned tags, modules, brief, P01–P09 coverage, 8 tabs and local links OK')
# Check the order of teaching and the documented handoffs, not product execution.
positions=[]
start=1
for row in rows:
 n=int(row[1])
 seg=s.split(f'### 第 {n} 章　')[1].split('### 第 ')[0].split('## 4. 概念')[0]
 positions.append((n,start,start+int(row[-1])-1,seg))
 start+=int(row[-1])
for n,items in {
 2:['python lab.py inspect','--replay','--live','**自己做**','**练完再交接**'],
 3:['reply(messages, tools)','tool_calls','dispatch','tool_call_id'],
 4:['原助手消息','python -m edualc ask','ask --live','合书'],
 5:['/help','/step','/model'],
 9:['cd ..','pycache_prefix','addSuccess','本轮专用报告','未修副本'],
 12:['外部只读 checks','/verify'],
 13:['report.py','update'],
 17:['/model','**17.5**','--fixture wrong.json'],
 21:['run task.json --live','新建已写盘','--fixture wrong.json','resume task-21 --fixture responses.json','resume task-live --live','交付方','验收者']
}.items():
 seg=positions[n-1][-1]
 cursor=0
 for item in items:
  ix=seg.find(item,cursor)
  assert ix>=0,(n,item)
  cursor=ix+len(item)
for k in ('PRD','UI-DESIGN','ARCHITECTURE','ROADMAP'):
 assert '/model' in files[k]
assert '1–17 的助手模块' not in s
print('learning sequence and handoff references OK')
print('body page budgets',[(n,first,last) for n,first,last,_ in positions if n in (1,2,4,9,21)])
for n in (2,3,4,5,17):
 seg=positions[n-1][-1]
 assert '{advanced}' not in seg
for n,items in {1:['大语言模型','为什么选 DeepSeek'],2:['DEEPSEEK_API_KEY','check-config','gateway.send','--live','第一答和追问'],3:['probe --live','同号结果'],4:['ask --live','回传'],5:['/model alt'],17:['Anthropic','/model other']}.items():
 for item in items:assert item in positions[n-1][-1],item
for name,doc in files.items():
 assert 'EDUALC_GATEWAY_URL' not in doc and 'EDUALC_API_KEY' not in doc
print('Live teaching path and credentials checked in planning files only')
