"""Build the curated English reading sample from the same three chapters."""
import json,subprocess,shutil,tempfile
from pathlib import Path
b=Path(__file__).resolve().parents[1]
picks={'04-loop':'Run a local read in ch04/end. Build the loop in ch04/start.',
       '08-edit':'Use three copies of ch08/start for the manual edit, a single fix and a recovery in one session.', 
       '14-project':'Install Edualc using the sample guide. Work in ch14/start. Save end for after your first delivery.'}
with tempfile.TemporaryDirectory(dir=b.parent) as temp:
    draft=Path(temp)
    shutil.copytree(b/'chapters',draft/'chapters')
    shutil.copytree(b/'front',draft/'front')
    for name in ('code','cover.png','glossary.yaml','book.yaml'):
        (draft/name).symlink_to((b/name).resolve())
    front=draft/'front/en'
    rows=['## Contents of Volume I','', '| Chapter | Topic | Sample |','|---|---|---|']
    for n,key in enumerate(json.loads((b/'book.yaml').read_text())['chapters'],1):
        path=draft/'chapters'/key/'chapter.yaml'
        data=json.loads(path.read_text())
        if key in picks:
            data['requiresNote']=picks[key]
            path.write_text(json.dumps(data,ensure_ascii=False))
        rows.append(f'| {n} | {data["title"]["en"]} | {"Full" if key in picks else ""} |')
    (front/'preface.md').write_text('\n'.join(rows)+'''

## Pick a problem

Why does a closed task still turn up in search? In Chapter 4 you give the model a way to check the file. In Chapter 8 you can refuse an edit, approve a fresh proposal and try undoing it. Chapter 14 gives you a new ticket. Can your colleague use the feature after you close the assistant?

You write Edualc, a coding assistant in Python. It helps you maintain TaskFlow, a small task tracker. All three chapters have offline paths. Read about live calls here, but wait until you have checked the cost and data instructions in Chapter 2 before sending a request.
''')
    (front/'how-to-use.md').write_text('''## Get the code

Open the [companion repository](https://github.com/airplanecraft/books-edualc/tree/taskflow). On the taskflow branch, choose Code, then Download ZIP. Extract the archive. Use Python 3.12 wherever you see python below. Begin each chapter in a fresh copy of its folder. Work in start and compare with end.

For a quick run, type these two lines in ch04/end. The script mode runs local rules. A replay shows a saved response. Both are free and neither can answer a new open question.

```sh
python lab.py test
python -m edualc ask "Read the marker in line"
```

## Try the final assignment

Run these three lines from the repository root. Compare the digest on the last line with the entry in releases/SHA256SUMS.

```sh
cd ch13/start
python -m venv run-env
python lab.py digest
```

On macOS or Linux, run these two lines.

```sh
wheel="../../releases/edualc-1.0.0-py3-none-any.whl"
./run-env/bin/python -m pip install --no-index "$wheel"
```

On Windows, use PowerShell instead.

```powershell
$wheel = "..\\..\\releases\\edualc-1.0.0-py3-none-any.whl"
.\\run-env\\Scripts\\python.exe -m pip install --no-index "$wheel"
```

Stay in ch13/start and run this command.

```sh
python lab.py export-install
```

At the first prompt, enter the interpreter path before -m in your install command. At the second, enter ../../releases/edualc-1.0.0-py3-none-any.whl without quotes. Save both paths printed by the command. Return to the repository root and follow Chapter 14. Use only installation records you created. Check the code before approving a run.
''')
    for ext in ['pdf','epub']:
        subprocess.run(['node',b.parents[1]/'tools/src/cli.ts','build',draft,'--lang','en','--sample',','.join(picks),'--format',ext,'--out',b/'delivery'/f'edualc-volume-1-en-preview.{ext}'],check=True)
