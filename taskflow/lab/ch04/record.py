"""Record local runs without a model call."""
import json,os,sys,platform,subprocess
from pathlib import Path
from datetime import datetime,timezone
b=Path(__file__).resolve().parents[2]
for name,cmd in [('search',['-m','edualc','ask','Why are completed tasks listed?']),('marker',['-m','edualc','ask','Read the marker in line']),('check',['lab.py','test'])]:
    data=subprocess.check_output([sys.executable,'-B',*cmd],env=dict(os.environ,OFFLINE='1'),text=True,cwd=b/'code/ch04/end')
    trace=dict(version=1,lesson='04-loop',recordedAt=datetime.now(timezone.utc).isoformat(),model='none',framework='Python',frameworkVersion=platform.python_version(),command=['python',*cmd],env={'OFFLINE':'1'},entry='ch04/end/'+('lab.py' if name=='check' else 'edualc/__main__.py'),steps=[dict(kind='stdout',text=data)])
    (b/f'chapters/04-loop/traces/{name}.json').write_text(json.dumps(trace,indent=2)+'\n')
    print(data.splitlines()[-1])
