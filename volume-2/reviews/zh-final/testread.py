from pathlib import Path
import ast,re,os,sys,tempfile,subprocess,zipfile
b=Path("books/edualc/volume-2").resolve()
with tempfile.TemporaryDirectory() as t:
    zipfile.ZipFile(b/'delivery/books-edualc-2.zip').extractall(t)
    root=Path(t)/'books-edualc-2'
    c=root/'ch06/start'
    p=c/'hooks.py'
    completed=(c.parent/'end/hooks.py').read_text()
    source=next(b.glob('chapters/06*/zh/chapter.md')).read_text()
    scope={}
    os.chdir(c)
    sys.path.insert(0,str(c))
    errors=[]
    for kind,body in re.findall(r'^```(listing[^\n]*|python)\n(.*?)^```',source,re.M|re.S):
        if kind.startswith('listing'):
            region=kind.split('region=')[1]
            pat='# region: '+region+'.*?# endregion'
            p.write_text(re.sub(pat,lambda _:re.search(pat,completed,re.S)[0],p.read_text(),flags=re.S))
        else:
            for stmt in ast.parse(body).body:
                if ast.unparse(stmt)=='exit()':break
                try:exec(compile(ast.Module(body=[stmt],type_ignores=[]),'chapter6','exec'),scope)
                except ValueError as e:
                    print('expected',e)
                    errors.append(str(e))
    assert len(errors)==3 and scope['passed']['status']=='passed'
    scope['box'].cleanup()
    os.chdir(root/'ch11/start')
    src=next(b.glob('chapters/11*/zh/chapter.md')).read_text()
    head=re.search(r'```python\n(import multiprocessing.*?)```',src,re.S)[1]
    complete=Path('../end/workers.py').read_text()
    Path('workers.py').write_text(head+'\n'+'\n'.join(re.findall(r'# region: \w+\n(.*?)# endregion',complete,re.S)))
    subprocess.run([sys.executable,'lab.py','test','all'],check=True)
    os.chdir(b)
