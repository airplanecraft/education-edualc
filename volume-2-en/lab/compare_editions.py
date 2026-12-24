"""Compare structure and answer keys with the Chinese final."""
import json,re
from pathlib import Path
from yaml import safe_load
base=Path(__file__).resolve().parents[1]
ref=base.with_name("volume-2")
diffs=0
for c in sorted((base/'chapters').iterdir()):
    if not (c/'en/chapter.md').exists():continue
    def inspect(d):
        read=lambda file:(d/file).read_text()
        md=read('chapter.md')
        quiz=safe_load(read('quiz.yaml'))['questions']
        exercises=safe_load(read('exercises.yaml'))['exercises']
        return dict(headings=re.findall(r'^## (\d+\.\d+)',md,re.M),
           directives=re.findall(r'^```(?:output|figure|listing).*',md,re.M),
           quiz=[(q['id'],q['type'],q.get('answer')) for q in quiz],
           exercises=[(q['id'],q['solution']) for q in exercises])
    orig=inspect(ref/'chapters'/c.name/'zh')
    eng=inspect(c/'en')
    print(c.name,*[len(v) for v in eng.values()])
    for key in orig:
        if orig[key]!=eng[key]:
            print(key,'differs',str(orig[key])[:180],str(eng[key])[:180])
            diffs+=1
    for f in [*(c/'en').glob('*'),*(c/'figures').glob('*.en.yaml')]:
        if re.search(r'[\u3400-\u9fff]',f.read_text()):
            print('CJK characters',f);diffs+=1
if diffs:raise SystemExit(diffs)
