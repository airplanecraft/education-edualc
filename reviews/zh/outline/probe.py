from itertools import permutations,product
import sys,tempfile,subprocess
print(sys.version.split()[0])
for a,b in [('A10','A2'),('A11','A3'),('A1','A2')]:
 print(a,b,min(a,b),min(a,b,key=lambda t:int(t[1:])))
for seq in permutations(['A2','A10']):
 for removed in (set(),{'A10'},{'A2','A10'}):
  q=[x for x in dict.fromkeys(seq+seq) if x not in removed]
  print(seq,sorted(removed),q,q[0] if q else 'WAIT')
with tempfile.TemporaryDirectory() as d:
 p=subprocess.run([sys.executable,'-m','unittest','discover','-s',d],capture_output=True,text=True)
 print('empty discover',p.returncode,p.stderr.strip())
p=subprocess.run([sys.executable,'-c','import unittest; r=unittest.TextTestRunner().run(unittest.TestSuite());print(r.testsRun,r.wasSuccessful())'],capture_output=True,text=True)
print('custom runner, no exit mapping',p.returncode,p.stdout.strip(),p.stderr.strip())
from pathlib import Path
with tempfile.TemporaryDirectory() as d:
 t=Path(d)/'test_desk.py'
 for source in ["@unittest.skip('unavailable')\n    ",""]:
  t.write_text('import unittest\nclass TestQueue(unittest.TestCase):\n    '+source+'def test_two_digits(self): self.assertEqual(2,2)\n')
  p=subprocess.run([sys.executable,'-B','-m','unittest','discover','-s',d,'-v'],capture_output=True,text=True)
  print('skip vs run',p.returncode,p.stderr.strip())
