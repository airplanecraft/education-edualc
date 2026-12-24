import re,json,hashlib
from pathlib import Path
b=Path('books/edualc/volume-2')
s=(b/'outline.md').read_text()
t=(b/'outline-brief.md').read_text()
rows=re.findall(r'^\|(\d\d)\|([^|]+)\|([^|]+)\|([^|]+)\|(\d+)\|',s,re.M)
assert len(rows)==12
for k,n,pr,file,pages in rows:
 i=int(k)
 assert f'### 第 {i} 章　{n}' in s,(i,n)
 assert f'**{i}　{n}**　{pages} 页' in t,(i,n)
 assert all(int(j)<i for j in re.findall('[0-9]+',pr))
 for j in range(1,4):
  assert s.count(f'#### {i}.{j}　')==1
  assert f'图 {i}.{j}' in s or f'速查卡 {i}.{j}' in s,(i,j)
assert sum(int(r[-1]) for r in rows)==240
assert 'airplanecraft/books-edualc-2.git' in s
print('12 chapters, 36 sections, 36 figure plans, 240+40=280 planned pages')
print(hashlib.sha256(s.encode()).hexdigest())
