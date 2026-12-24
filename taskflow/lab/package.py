import re,shutil,json
from pathlib import Path
b=Path(__file__).resolve().parents[1]
root=b/'code'
def change(f,a,z):
    t=f.read_text()
    if a in t:f.write_text(t.replace(a,z))
for i in range(1,5):
    name=f'ch{i:02}'
    ch=root/name
    for step in ['start','end']:
        base=ch/step
        if i>=2:
            shutil.copy(root/'ch02/start/.env.example',base/'.env.example') if base!=root/'ch02/start' else None
            if i>2:
                shutil.copy(root/'ch02/end/edualc/gateway.py',base/'edualc/gateway.py')
                shutil.copy(root/'ch02/end/edualc/recording.json',base/'edualc/recording.json')
                change(base/'edualc/console.py','if make_payload(request["model"], messages) != request:', 'expected = make_payload(request["model"], messages)\n                if "max_tokens" in request:\n                    expected["max_tokens"] = gateway.MAX_OUTPUT\n                if expected != request:')
    text=next((b/'chapters').glob(f'{i:02}-*/zh/chapter.md')).read_text()
    listing=re.findall(r'listing id=([\d.]+) file=([^ ]+) region=(\S+)',text)
    names=['Observe the TaskFlow bug','Make two model requests','Dispatch a file request','Build a bounded agent loop']
    extras=['python -m edualc demo','python -m edualc.chat --replay','python -m edualc probe --replay','python -m edualc ask "Read the marker in line"']
    note=['Change T2 to done in taskflow/tasks.json. The extra matches are intentional.','Replay requires both exact questions from the root README.','Only the fixed key line is registered. The optional rules exercise belongs in a separate copy.','Try changing the sole marker in taskflow/search.py. Compare the two original live exchanges in edualc/ask.json and edualc/ask-alternate.json.']
    (ch/'README.md').write_text(f"""# {i}. {names[i-1]}

From the repository root, use Python 3.12. Change into **start** to write your own solution. Replace start with **end** for the completed example.

```sh
cd {name}/start
python lab.py check-start
python lab.py demo
```

After completing the listings, run these commands from the same folder:

```sh
python lab.py test
{extras[i-1]}
```

{note[i-1]} See [setup and practice](../README.md) for the offline and live paths.

"""+'\n'.join(f'- [{file.split("/",1)[1]}]({file.split("/",1)[1]}) — Listing {num}, {region}' for num,file,region in listing)+'\n')
