import json,subprocess,shutil,pathlib
def lab(d,args):
 print(d,args,flush=True); subprocess.run(['python','lab.py',*args.split()],cwd=d,check=True)
for ch,v in json.load(open('modules.json')).items():
 d=pathlib.Path(ch)
 for m in v['modules']: shutil.copyfile(d/'end'/m,d/'start'/m)
 for a in ['test all','save-part']:lab(d/'start',a)
for a in ['assemble','build','install-check','acceptance','select-build']:lab('ch13/start',a+' --mine')
for a in ['select-build --mine','probe stale-binding','init-repo --pair']:lab('ch14/start',a)
