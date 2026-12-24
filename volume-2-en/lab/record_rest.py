"""Re-run the English offline outputs in disposable copies of the reader ZIP."""
from pathlib import Path
from importlib.metadata import version
import datetime, json, os, platform, re, shutil, subprocess, sys, tempfile, zipfile
book = Path(__file__).resolve().parents[1]
with tempfile.TemporaryDirectory() as td:
    work=Path(td).resolve()
    with zipfile.ZipFile(book/'delivery/books-edualc-2.zip') as z:
        z.extractall(work)
    code=work/'books-edualc-2'
    env=dict(os.environ,OFFLINE='1',TMPDIR=str(work))
    def run(cwd,*args):
        return subprocess.run([sys.executable,'lab.py',*args],cwd=cwd,env=env,
            input='',capture_output=True,text=True,timeout=150,check=True).stdout
    failures=[]
    for p in sorted((book/'chapters').glob('*/traces/*.json')):
        key='ch'+p.parts[-3][:2]
        if key<'ch03' or (len(sys.argv)>1 and key not in sys.argv[1:]): continue
        t=json.loads(p.read_text())
        src=code/t['entry']
        folder=src.parent
        try:
            if key=='ch13':
                for k,v in json.loads((code/'modules.json').read_text()).items():
                    lab=code/k/'start'
                    for name in v['modules']: shutil.copy(code/k/'end'/name,lab/name)
                    run(lab,'save-part')
                lab=code/'ch13/start'
                for cmd in ['assemble --mine','build --mine','install-check --mine','acceptance --mine','select-build --mine','init-repo --integrated','export']:
                    run(lab,*cmd.split())
                folder=Path((lab/'.handoff').read_text())
                assert (folder/'lab.py').read_bytes()==src.read_bytes()
                run(folder,'verify-release')
                run(folder,'install')
            text=run(folder,*t['command'][2:]).replace(str(work),'<temp>').replace(sys.executable,'<python>')
            text=re.sub(r'<temp>/[^\s]+/board.html','<temporary-path>/board.html',text)
            print(key,p.name,len(text),text==t['steps'][-1]['text'],flush=True)
            assert text.strip()
            t.update(recordedAt=datetime.datetime.now(datetime.timezone.utc).isoformat(),
                frameworkVersion=version("mcp") if t["framework"]=="MCP Python SDK" else platform.python_version(),env={'OFFLINE':'1'},
                steps=[dict(kind='code',text=src.read_text()),dict(kind='stdout',text=text)])
            p.write_text(json.dumps(t,indent=2)+'\n')
        except Exception as exc:
            failures.append(p.name)
            print(key,exc,getattr(exc,'stderr','')[-450:],flush=True)
    if failures: raise SystemExit(str(failures))
