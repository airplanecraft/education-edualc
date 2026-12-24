from pathlib import Path
import re,hashlib
p=Path('books/edualc/volume-2')
s=(p/'outline.md').read_text()
b=(p/'outline-brief.md').read_text()
rows=re.findall(r'^\|(\d\d)\|([^|]+)\|P\d\|([^|]+)\|[^|]+\|([^|]+)\|(\d+)\|',s,re.M)
assert [int(r[0]) for r in rows]==list(range(1,15))
for k,t,d,g,n in rows:
 i=int(k)
 assert all(0<int(j)<i for j in re.findall(r'\d+',d))
 assert len(g.split('、'))<=5
 for doc in (s,b):assert doc.count(f'### 第 {i} 章　{t}\n')==1
 sec=re.findall(rf'^#### {i}\.(\d+)　(.+)$',s,re.M)
 assert sec==re.findall(rf'^- {i}\.(\d+)　(.+)$',b,re.M)
 assert [int(x[0]) for x in sec]==list(range(1,len(sec)+1))
assert sum(int(x[-1]) for x in rows)==272
assert s.count('#### ')==68
assert s.count('**合书独做**')==s.count('**中级变式**')==14
assert len(set(re.findall(r'图 (\d+\.\d+)',s)))==54
for doc in (s,b):
 for l in re.findall(r'\]\(([^)]+)\)',doc):
  if not l.startswith('https://'):assert (p/l).is_file(),l
 assert 'airplanecraft/books-edualc-2' in doc
print('14 chapters, 68 sections, 54 figure IDs, 272 + 40 = 312 planned pages; TOCs, dependencies, exercises, local links OK')
print(hashlib.sha256(s.encode()).hexdigest())
pages={int(x[0]):int(x[-1]) for x in rows}
sample=[4,11,12]
assert sum(pages[i] for i in sample)==72
assert sum(pages.values())+40<=320
for word in ['save-part','assemble --mine','install-check --mine','acceptance --mine','select-build --mine','--source live','--source replay','--profile dispatch','11.7','13.5','13.6']:
 assert word in s,word
assert all('4、11、12' in f for f in [s,b])
print('Sample 4/11/12 = 72 planned pages, build and model routes present')
