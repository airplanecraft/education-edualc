"""Write a chapter-indexed list of examples and verify inline command text."""
from pathlib import Path
import re, subprocess, sys, json
root = Path(__file__).resolve().parents[1]
pdf = root / 'delivery/edualc-volume-2-en.pdf'
readers = {'poppler': ['pdftotext','-layout',str(pdf),'-'], 'pdfkit': [sys.argv[1],str(pdf)]}
texts = {k: subprocess.check_output(v, text=True) for k,v in readers.items()}
inventory = []
for path in sorted(root.glob('chapters/*/en/chapter.md')):
    section = ''
    block = None
    for n,line in enumerate(path.read_text().splitlines(),1):
        if line.startswith('## '):
            section = line[3:].split()[0]
        if line.startswith('```'):
            if block is not None:
                block = None
            else:
                block = line[3:].split(' ')[0]
            continue
        if block:
            if block not in ['bash','sh','text','console','python','powershell'] or not line.strip():
                continue
            inventory.append([section,n,block,line])
        else:
            for cmd in re.findall(r'`((?:git|python[0-9.]*|py|source|cd|pip|echo|/\w+) [^`\n]+)`',line):
                matches = []
                for name,t in texts.items():
                    if cmd in t:
                        matches.append(name)
                    elif cmd in re.sub(r'\s+', ' ', t):
                        matches.append(name+'-wrapped')
                    else:
                        print('inspect',name,section,n,cmd)
                inventory.append([section,n,'inline',cmd,matches])
print(len(inventory), 'lines and inline commands')
Path(sys.argv[2]).write_text(json.dumps(inventory,ensure_ascii=False,indent=1)+'\n')


out=['# Edualc, Volume II — Commands by section','',
     'Use these lines alongside each exercise. Some show intentional failures, sample IDs or old approvals. Use your own paths and request IDs. Never run this file as a script.','',
     'Use the full English companion at tag `book-v2-ch14.6`. Start in the directory named in each section. Enter slash commands at the assistant prompt.','']
labels={'bash':'Bash','sh':'System terminal','powershell':'PowerShell','python':'Python example','console':'Terminal','text':'Example text or assistant input','inline':'In the text'}
lastsection = None
for section, n, kind, line, *rest in inventory:
    if section != lastsection:
        path = next(root.glob('chapters/'+section.split('.')[0].zfill(2)+'-*/en/chapter.md'))
        heading = next(l for l in path.read_text().splitlines() if l.startswith('## '+section+' '))
        out.extend([heading,''])
        lastsection = section
        prev = -100
    if kind != 'inline' and n == prev+1 and kind == lastkind:
        out.insert(-2,line)
    else:
        out.extend([labels[kind],'','```'+(kind if kind in ('sh','bash','python','powershell') else 'text'),line,'```',''])
    prev,lastkind=n,kind


(root/'delivery/commands-en.md').write_text('\n'.join(out)+'\n')
