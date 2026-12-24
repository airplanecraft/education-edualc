from pathlib import Path
import re,ast
root=Path(__file__).resolve().parents[1]/'code'
for p in root.rglob('*.py'):
    if any(x.startswith('.') for x in p.relative_to(root).parts):continue
    t=p.read_text()
    if re.match(r'^"""\S.*\nBook: Chapter \d+, section \d+\.\d+\nRun: python ',t):continue
    rel=str(p.relative_to(root))
    chapter=int(re.search('ch([0-9]+)',rel)[1])
    part={'gateway':3,'console':3,'tools':2,'loop':2,'line':3,'lab':2}.get(p.stem,1)
    if p.stem=='line':desc='Select the next ticket.'
    else:desc={'lab':'Check this exercise from the chapter directory.','__init__':'Edualc chapter package.','__main__':'Route commands for this chapter.','demo':'Show the desk and the local diagnostic.','chat':'Build and send practice messages.','console':'Choose a local or live conversation.','tools':'Validate and execute a read request.','loop':'Run a bounded conversation.'}.get(p.stem,'Check the chapter exercise.')
    if ast.get_docstring(ast.parse(t)):
        doc=ast.parse(t).body[0]
        desc=ast.get_docstring(ast.parse(t)).splitlines()[0]
        t='\n'.join(t.splitlines()[doc.end_lineno:])+'\n'
    cmd='lab.py test' if rel.startswith('ch') else (rel if rel.startswith('solutions') else '-m unittest discover -s tests')
    p.write_text(f'"""{desc}\nBook: Chapter {chapter}, section {chapter}.{part}\nRun: python {cmd}\n"""\n'+t)
