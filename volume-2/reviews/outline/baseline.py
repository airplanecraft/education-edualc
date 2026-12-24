from pathlib import Path
import runpy,subprocess as sp
p=Path('books/edualc/taskflow-source')
print(sp.check_output(['git','-C',p,'rev-parse','HEAD'],text=True).strip())
search=runpy.run_path(str(p/'ch09/end/fixed/taskflow/search.py'))['search']
today=runpy.run_path(str(p/'ch14/end/today/main.py'))['today']
rows=[['Web','T8','Login button','open',2],['API','T8','Login token','open',1],['Web','T5','Export report','open',1],['Web','T1','Login timeout','done',1]]
def probe(project):
 a=[dict(id=i,title=t,status=s,priority=r) for k,i,t,s,r in rows if k==project]
 return search(a,'login'),today([f"{x['id']}:{x['status']}:{x['priority']}" for x in a])
for s in ['open','done']:
 rows[1][3]=s
 print('API T8',s,[(k,probe(k)) for k in ('Web','API','Docs')])
 assert probe('Web')==(['T8'],['T5','T8']) and probe('API')==((['T8'],['T8']) if s=='open' else ([],[]))
assert today(['T5:open:1','T8:open:2','T3:open:2'])==['T5','T8','T3']
assert today(['T5:open:1','T3:open:2','T8:open:2'])==['T5','T3','T8']
