"""Rehearse editing and saving on a fresh reader copy. Never touch student work."""
import json, sys, subprocess, tempfile, os, shutil
from pathlib import Path
code=Path(__file__).resolve().parents[1]/"code"
sys.path.insert(0,str(code))
from parts import read_part,copy_files
def run(cwd,*args,fail=False):
    p=subprocess.run([sys.executable,'lab.py',*args],cwd=cwd,env=dict(os.environ,OFFLINE="1"),
        input='',capture_output=True,text=True,timeout=80)
    assert bool(p.returncode)==fail, (cwd,args,p.stdout[-400:],p.stderr[-500:])
    return p.stdout.strip()
def exercise(base,key,info):
    copy_files(code,base,info['clone'])
    lab=base/key/'start'
    run(lab,'check-start')
    run(lab,'test','all',fail=True)
    copy_files(base/key/'end',lab,info['modules'])
    run(lab,'test','all')
    run(lab,'save-part')
    one=base/'my-build'/key/'1'
    read_part(one,key,info['modules'])
    run(lab,'import-part',str(one))
    read_part(one.parent/'2',key,info['modules'])
    bad=one/info['modules'][0]
    bad.write_bytes(bad.read_bytes()+b'\n')
    run(lab,'import-part',str(one),fail=True)
    print(key,'PASS check-start, unfinished, test, save, import, altered module rejected',flush=True)
if __name__=='__main__':
    with tempfile.TemporaryDirectory() as tmp:
        for key,info in json.loads((code/'modules.json').read_text()).items():
            if not sys.argv[1:] or key in sys.argv[1:]:
                exercise(Path(tmp),key,info)
