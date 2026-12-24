"""Rebuild the first chapter's offline traces in a disposable lab."""
from pathlib import Path
from datetime import datetime, timezone
import json, os, platform, shutil, subprocess, sys, tempfile
book=Path(__file__).resolve().parents[1]
out=book/'chapters/01-first/traces'
with tempfile.TemporaryDirectory() as work:
    lab=Path(work)/'ch01/start'
    shutil.copytree(book/'code/ch01/start',lab,ignore=shutil.ignore_patterns('__pycache__','.binding'))
    shutil.copyfile(book/'code/ch01/end/entry.py',lab/'entry.py')
    def run(args,stdin=''):
        return subprocess.run([sys.executable,*args],check=True,cwd=lab,text=True,
                env=dict(os.environ,OFFLINE='1',TMPDIR=work),input=stdin,capture_output=True).stdout
    def record(name,args,entry,stdin=''):
        raw=run(args,stdin)
        text=raw.replace(str(Path(work).resolve()),'<temp>').replace(work,'<temp>')
        data=dict(version=1,lesson='01-first',recordedAt=datetime.now(timezone.utc).isoformat(),
            model='none',framework='Python',frameworkVersion=platform.python_version(),
            command=['python',*args],env={'OFFLINE':'1'},entry='ch01/start/'+entry,
            steps=[dict(kind='code',text=(lab/entry).read_text()),dict(kind='stdout',text=text)])
        (out/(name+'.json')).write_text(json.dumps(data,indent=2)+'\n')
    record('cards',['lab.py','try','--finish','Web:T5'],'lab.py')
    run(['lab.py','prepare','search'])
    record('repair',['-m','edualc','--learn'],'edualc/__main__.py',
           '/diff\n/reject\n/propose\n/diff\n/approve\n/verify\n/approve-tests\n/exit\n')
