"""Check that rendered editions and the shipped code ZIP reflect the release tree."""
from pathlib import Path
import json,re,subprocess,zipfile,hashlib,sys
from xml.etree import ElementTree as ET
book=Path(__file__).resolve().parents[1]
manifest=json.loads((book/'book.yaml').read_text())
version=manifest['verified']['version']
code=book/'code'
def git(*args):
    return subprocess.check_output(['git',*args],cwd=code)
expanded='book-v2-ch14.6'
assert git('rev-parse','HEAD')==git('rev-parse',expanded)
# The lab is additive. All printed listings and existing exercises stay at the book tag.
for filename in git('ls-tree','-r','--name-only','book-v2-ch14.4').decode().splitlines():
    if filename not in ('README.md','ch12/README.md'):
        assert git('show','book-v2-ch14.4'+':'+filename)==(code/filename).read_bytes(),filename
assert git('status','--porcelain')==b''
chinese=re.compile(r'[\u3400-\u9fff]')
with zipfile.ZipFile(book/'delivery/books-edualc-2.zip') as z:
    paths=git('ls-files').decode().splitlines()
    assert {i.split('/',1)[1] for i in z.namelist() if not i.endswith('/')}==set(paths)
    for name in paths:
        raw=z.read('books-edualc-2/'+name)
        assert raw==(code/name).read_bytes(),name
        if not name.endswith('.whl'):
            assert not chinese.search(raw.decode()),name
    print(expanded,'tracked files matched',len(paths))
for path in (book/'chapters').glob('*/traces/*.json'):
    t=json.loads(path.read_text())
    expected={'MCP Python SDK':'2.3.0','Python':'3.12.12'}[t['framework']]
    assert t['frameworkVersion']==expected,path
    assert t['steps'][0]['text']==(code/t['entry']).read_text(),path
print('Trace entries, Python and SDK versions matched')
for sample in (False,True):
    stem=book/'delivery'/('edualc-volume-2-en'+('-preview' if sample else ''))
    pdf=stem.with_suffix('.pdf')
    text=subprocess.check_output(['pdftotext','-layout',pdf,'-'],text=True)
    assert not chinese.search(text)
    assert version in text
    assert 'MCP Python SDK 3.12' not in text
    urls=subprocess.check_output(['pdfinfo','-url',pdf],text=True)
    items=[4,11,12] if sample else range(1,15)
    for n in items:assert f'books-edualc-2/tree/main/ch{n:02}' in urls, n
    assert len(re.findall(r'\d+\.\d+ →',text))==len(items)*6
    with zipfile.ZipFile(stem.with_suffix('.epub')) as z:
        files=[i for i in z.namelist() if '/ch-' in i and i.endswith('.xhtml')]
        assert len(files)==len(items),files
        for file in files:
            body=z.read(file).decode()
            assert 'books-edualc-2/tree/main/ch' in body,file
            assert not chinese.search(body)
    print(stem.name,'English content, answer count and chapter links verified')
