"""Editorial feasibility checks only. No Edualc import, credentials or network."""
import copy
import json
import subprocess
import sys
import tempfile
from pathlib import Path

print("Python", sys.version.split()[0])
with tempfile.TemporaryDirectory() as tmp:
    root=Path(tmp)
    def run(*args):
        return subprocess.run([sys.executable,'-B',*args],cwd=root,capture_output=True,text=True,timeout=10)
    first=run('-c','message="unique-42"; print(message)')
    second=run('-c','print(globals().get("message"))')
    assert first.stdout.strip()=='unique-42' and second.stdout.strip()=='None'
    print('2.2 separate processes do not share local messages')
    messages=[{'role':'user','content':'question'},{'role':'assistant','content':'one'}]
    snap=copy.deepcopy(messages)
    messages[-1]['content']='two'
    assert snap[-1]['content']=='one'
    print('11.1 earlier snapshot remains unchanged')
    (root/'checks').mkdir()
    (root/'checks/test_example.py').write_text("""import unittest,os
class Check(unittest.TestCase):
    def test_first(self): pass
    def test_second(self):
        if os.path.isfile('skip'): self.skipTest('exercise')
""")
    baseline=run('-m','unittest','discover','-s','checks')
    required={'test_example.Check.test_first','test_example.Check.test_second'}
    assert baseline.returncode==0 and all(i not in baseline.stdout+baseline.stderr for i in required)
    (root/'reporter.py').write_text("""import unittest,sys,json,pathlib
class Report(unittest.TextTestResult):
    def addSuccess(self, test):
        super().addSuccess(test)
        success.append(test.id())
success=[]
suite=unittest.defaultTestLoader.discover('checks')
result=unittest.TextTestRunner(resultclass=Report).run(suite)
pathlib.Path('report').write_text(json.dumps([sys.argv[1],sys.argv[2],success]))
sys.exit(0 if result.wasSuccessful() else 1)
""")
    def accept(proc,run_id,version):
        try:
            r,v,ids=json.loads((root/'report').read_text())
            return proc.returncode==0 and (r,v)==(run_id,version) and required.issubset(ids)
        except (FileNotFoundError, ValueError):
            return False
    result=run('reporter.py','first','a')
    assert accept(result,'first','a')
    assert not accept(result,'next','a') and not accept(result,'first','b')
    (root/'report').unlink()
    assert not accept(result,'first','a')
    (root/'skip').touch()
    skipped=run('reporter.py','next','a')
    assert skipped.returncode==0 and not accept(skipped,'next','a')
    print('9.3 default output lacks full IDs; child report accepted; stale run, changed version, missing report and skipped mandatory test rejected')
# A correct source path alone cannot show which code was loaded.
import os
with tempfile.TemporaryDirectory() as tmp:
    root=Path(tmp)
    f=root/'line.py'
    def write(v):
        f.write_text(f'x={v}\n')
        os.utime(f,(1700000000,1700000000))
    def load(*args):
        return subprocess.check_output([sys.executable,'-E',*args,'-c','import line;print(line.x)'],cwd=root,text=True).strip()
    write(1)
    assert load()=='1'
    write(2)
    assert load('-B')=='1'
    cache=root/'new'
    cache.mkdir()
    assert load('-B','-X',f'pycache_prefix={cache}')=='2'
    print('9.3 old cache reproduces stale value 1; new empty cache reads current value 2')

# Teaching examples only. Do the two exercises distinguish the cases?
messages, events = [], []
for question in ("显示下一位，保留原票面", "显示下一位"):
    messages.append(question)
    events.append(messages[-1])
    messages.clear()
assert not messages and len(events) == 2
assert ["保留原票面" in text for text in events] == [True, False]
print("10.1 independent text survives clearing the conversation; marker only in request one")

create, update = ("main.py", "create"), ("main.py", "update")
def simulate_resume(ceiling, action, enable, approve, terminal=True):
    enabled = set()
    if terminal and enable and action in ceiling:
        enabled.add(action)
    return int(approve and action in enabled)

assert simulate_resume({create}, update, True, True) == 0
for target, enable, approve, terminal, writes in [
    (update, True, True, True, 1),
    (update, False, True, True, 0),
    (update, True, False, True, 0),
    (update, True, True, False, 0),
    (("other.py", "update"), True, True, True, 0),
]:
    assert simulate_resume({create, update}, target, enable, approve, terminal) == writes
print("21.2 policy example: create-only refuses update; scoped approval required; five cases passed")
