"""Check chapter 12's illustrative data using the Volume I today function."""
from pathlib import Path
from runpy import run_path
today = run_path(str(Path('books/edualc/taskflow-source/ch14/end/today/main.py')))['today']
def board(finished):
    pending = today(['T8:open:1','T9:'+finished+':2','T10:open:2'])
    dependency={'T10':'T9'}
    ready = [task for task in pending if dependency.get(task) not in pending]
    waiting = [(task,dependency[task]) for task in pending if task not in ready]
    print(f'T9 {finished}: {ready=} {waiting=}')
    return ready,waiting
assert board('open')==(['T8','T9'],[('T10','T9')])
assert board('done')==(['T8','T10'],[])
