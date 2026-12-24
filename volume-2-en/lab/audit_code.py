"""Inspect all reachable blobs without disclosing any matched secrets."""
from pathlib import Path
import subprocess,re,json
code=Path(__file__).resolve().parents[1]/'code'
def git(*args):
    return subprocess.check_output(['git',*args],cwd=code)
head=set()
for row in git('ls-tree','-r','HEAD').decode().splitlines():
    head.add(row.split()[2])
paths={}
for line in git('rev-list','--objects','--all').decode().splitlines():
    key,_,name=line.partition(' ')
    if name: paths[key]=name
bad=[]
count=0
for key,name in paths.items():
    if git('cat-file','-t',key).strip()!=b'blob':continue
    count+=1
    try:data=git('cat-file','blob',key).decode()
    except UnicodeDecodeError:
        if not name.endswith('.whl'):bad.append(('unexpected binary',name))
        continue
    if name.endswith('.json'):
        try:data+='\n'+json.dumps(json.loads(data),ensure_ascii=False)
        except ValueError:pass
    if re.search('[\u3400-\u9fff]',name+data):
        if key in head:bad.append(('CJK',name))
        else:print('historical only',name)
    if name.endswith('.env.example') and not re.search(r'(?m)^DEEPSEEK_API_KEY=$',data):bad.append(('example key',name))
    if re.search(r'(?i)(sk-[a-z0-9_-]{22,}|-----BEGIN [A-Z ]*PRIVATE KEY|/Users/|github_pat_|ghp_[A-Za-z0-9]{24})',data) or (not name.endswith('.env.example') and re.search(r'(^|/)\.env($|\.)',name)):
        bad.append(('inspect',name))
print('blobs',count,'flags',bad)
if bad: raise SystemExit(1)
