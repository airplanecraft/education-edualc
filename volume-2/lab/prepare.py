"""Install shared save/import commands and freeze a clean exercise file list."""
import ast
import json
import sys
from pathlib import Path
code=Path(__file__).resolve().parents[1]/"code"
names="entry project session memory skills hooks client plugin trees sidebar workers evaluate".split()
layout={}
header='''
if __name__ == "__main__":
    import sys as _sys
    from pathlib import Path as _Path
    if _sys.argv[1:2] in (["save-part"], ["import-part"], ["clone-lab"]):
        _here = _Path(__file__).resolve().parent
        _sys.path.insert(0, str(_here.parents[1]))
        from parts import dispatch as _parts
        _parts(_here, _sys.argv[1:])
'''
for i, name in enumerate(names[:int(sys.argv[1])],1):
    key=f'ch{i:02}'
    folder=code/key
    if i==8: name='edualc/plugin'
    assert (folder/'start'/f'{name}.py').exists(),name
    if i>1:
        lab=folder/'start/lab.py'
        text=lab.read_text()
        if 'from parts import dispatch' not in text:
            nodes=ast.parse(text).body
            pos=max([n.end_lineno for n in nodes if isinstance(n,ast.ImportFrom) and n.module=='__future__']+[nodes[0].end_lineno if isinstance(nodes[0],ast.Expr) else 0])
            lines=text.splitlines(True)
            lines.insert(pos,header)
            lab.write_text(''.join(lines))
    files=[str(x.relative_to(code)) for x in sorted(folder.rglob('*')) if x.is_file() and
        not any(p.startswith('.') or p in ('__pycache__','workspace','my-build') for p in x.relative_to(code).parts)
        and x.suffix not in ('.pyc','.log')]
    if i>=9:
        files+=['factory.py']+['fixture/'+p.name for p in (code/'fixture').glob('*.py')]
    layout[key]=dict(modules=[name+'.py'],clone=['modules.json','parts.py']+files)
(code/'modules.json').write_text(json.dumps(layout,indent=2)+'\n')
