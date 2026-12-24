"""Editorial counterexamples only. Does not import or test Edualc."""
from tempfile import TemporaryDirectory
from pathlib import Path
from shutil import copytree
from sys import version
print(version.split()[0])
events = [('request',1),('request',2),('read',1),('returned',1),('rejected',2)]
assert not any(k=='read' for k,i in events[:2])
assert [i for k,i in events if k=='read']==[1]
print('ch05,14: two tool requests, one read, one rejection')
def snapshot(p):
    return {f.relative_to(p): f.read_bytes() for f in p.rglob('*') if f.is_file()}
with TemporaryDirectory() as d:
    root = Path(d)
    origin = root / 'start'
    origin.mkdir()
    (origin/'tickets').write_text('A10\nA2\n')
    base = snapshot(origin)
    a,b = (copytree(origin,root/x) for x in ('a','b'))
    assert snapshot(a)==snapshot(b)==base
    (a/'tickets').write_text('A2\nA10\n')
    assert snapshot(b)==snapshot(origin)==base!=snapshot(a)
    assert snapshot(copytree(a,root/'dirty'))!=base
    print('ch12,18: original and B unchanged, reused A rejected')
ticket=['A10','A2','A10']
assert min(ticket,key=lambda t:int(t[1:]))=='A2'
assert next(t for t in ticket if t not in ['A2'])=='A10'
assert next((t for t in ticket if t not in ['A2','A10']),'WAIT')=='WAIT'
print('ch20: numeric A2, first arrival A10, everyone left WAIT')
