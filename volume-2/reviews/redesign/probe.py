"""Editorial fixture check only. No Volume II assistant or UI is executed."""
import runpy, subprocess
from pathlib import Path
p=Path('books/edualc/taskflow-source')
sha=subprocess.check_output(['git','-C',p,'rev-parse','HEAD'],text=True).strip()
assert sha=='f8063674105b02995433092089c9320b1276aa26'
print(sha)
search=runpy.run_path(str(p/'ch09/end/fixed/taskflow/search.py'))['search']
today=runpy.run_path(str(p/'ch14/end/today/main.py'))['today']
def sample(finished, integration=False):
    rows=[('Web','T5','Export report',1,None),('Web','T8','Login button',2,'T5'),('API','T8','Login token',1,None),('Web','T1','Login timeout',1,None)]
    if integration: rows.append(("API","T9","Review",2,None))
    result={}
    for project in ('Web','API','Docs'):
        local=[dict(id=t,title=title,rank=r,dep=d,status='done' if (k,t) in finished or t=='T1' else 'open') for k,t,title,r,d in rows if k==project]
        pending=today([f"{x['id']}:{x['status']}:{x['rank']}" for x in local])
        blocked=[x['id'] for x in local if x['id'] in pending and x['dep'] in pending]
        result[project]=(search(local,'login'),pending,[t for t in pending if t not in blocked],blocked)
    print(finished,result)
    return result
base=sample(set())
assert base['Web']==(['T8'],['T5','T8'],['T5'],['T8'])
assert base['API']==(['T8'],['T8'],['T8'],[])
unlocked=sample({('Web','T5')})
assert unlocked['Web']==(['T8'],['T8'],['T8'],[]) and unlocked['API']==base['API']
isolated=sample({('API','T8')})
assert isolated['Web']==base['Web'] and isolated['API']==base['Docs']==([],[],[],[])
scene=sample(set(),integration=True)
assert scene['API'][2]==['T8','T9'] and scene['Web'][2]==['T5']
print('Editorial routing example: expected API',scene['API'][2], 'if routed to Web',scene['Web'][2])
