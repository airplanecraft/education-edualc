from pathlib import Path
import re,hashlib,json
p=Path('books/edualc/outline.md')
s=p.read_text()
rows=[line.split('|')[1:-1] for line in s.splitlines() if line.startswith(('|基础|','|核心|','|进阶|'))]
assert len(rows)==18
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
assert figures==60
assert sum(int(x[-1]) for x in rows)==392
print(hashlib.sha256(p.read_bytes()).hexdigest())
print(len(ids),'chapters',sections,'main sections incl. electives',figures,'figures incl. cards',392,'pages budget')
print(','.join(ids))
