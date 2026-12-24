"""Use only a disposable copy, substituting end answers for typed reader listings."""
import tempfile,shutil,subprocess,sys,json,os
from pathlib import Path
from validate import exercise,code
root=Path(tempfile.mkdtemp(prefix="edualc-qualification-")).resolve()
print("SOURCE",root,flush=True)
shutil.copytree(code,root,dirs_exist_ok=True,ignore=shutil.ignore_patterns(".git",".env*","__pycache__","env",".venv","my-build",".binding",".handoff"))
def run(where,*args):
    print(where.name,args,flush=True)
    subprocess.run([sys.executable,'lab.py',*args],check=True,cwd=where,env=dict(os.environ,OFFLINE="1"))
for key,info in json.loads((code/'modules.json').read_text()).items():
    exercise(root,key,info)
here=root/'ch13/start'
for cmd in ['assemble --mine','build --mine','install-check --mine','acceptance --mine','select-build --mine','init-repo --integrated','export']:
    run(here,*cmd.split())
dest=Path((here/'.handoff').read_text())
external=root.parent/(root.name+"-recipient")
shutil.copytree(dest,external)
for cmd in ['verify-release','install','handoff-check --target delivered','handoff-check --target delivered --profile alternate']:
    run(external,*cmd.split())
print("PASS independent delivery",external)

here = root / "ch14/start"
for cmd in ["check-start", "probe stale-binding", "select-build --mine", "init-repo --pair"]:
    run(here,*cmd.split())
main = Path((here / ".binding").read_text())
top = main.parent
dest = Path((here / ".handoff").read_text())
drafts = top/"drafts"
drafts.mkdir()
for role,body in [("cli","return list(ready(project))"),("board","return (ready(project), waiting(project))")]:
    (drafts/(role+"_view.py")).write_text('from core import ready, waiting\nTITLE = "List"\n'
                                        'def view(project):\n    '+body+'\n')
def worker(*cmds):
    subprocess.run([sys.executable,'lab.py','work'],cwd=here,check=True,
                   input='\n'.join([*cmds,'/exit','']),text=True)
    return json.loads((top/"workers.json").read_text())["tasks"]
def approve(role):
    number=state[role]["request"]
    return worker('/tasks select '+role,'/diff','/approve '+number)
state = worker('/tasks add cli','/tasks add board','/tasks run parallel')
state = approve('board')
assert state['board']['phase']=='test' and state['cli']['phase']=='write'
old = state['cli']['request']
state = worker('/resume','/tasks select cli','/approve '+old)
assert state['cli']['phase']=='write' and state['cli']['request']!=old
for role in ['board','cli','cli']:
    state=approve(role)
for role in ['board','cli']:
    assert state[role]['phase']=='done'
    subprocess.run(['git','commit','-am','Complete '+role],cwd=top/role,check=True)
    subprocess.run(['git','merge','--no-edit',role],cwd=main,check=True)
failure=subprocess.run([sys.executable,'lab.py','export'],cwd=here,capture_output=True,text=True)
assert failure.returncode and 'Mismatch: Ops' in failure.stderr, failure
print('PASS wrong routing refused',failure.stderr)
p=main/'main.py'
p.write_text(p.read_text().replace('board_view.view("Mobile")','board_view.view(project)'))
subprocess.run(['git','commit','-am','Route requested team'],cwd=main,check=True)
run(here,'export')
other=external.with_name(external.name+'-graduate')
shutil.copytree(dest,other)
for cmd in ['verify-release','install','handoff-check --target delivered','handoff-check --target delivered --profile blind']:
    run(other,*cmd.split())
file=other/'delivered/core.py'
file.write_text(file.read_text()+'\n')
bad=subprocess.run([sys.executable,'lab.py','verify-release'],cwd=other,capture_output=True,text=True)
assert bad.returncode and "Changed file" in bad.stderr
print('PASS graduation, blind sample and tampered-file rejection')
