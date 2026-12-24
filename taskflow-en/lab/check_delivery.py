"""Compare the printed and electronic reader files with chapter commands."""
import re,sys,json,hashlib,zipfile,subprocess as sp,xml.etree.ElementTree as ET
from pathlib import Path
b=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else Path(__file__).resolve().parents[1]
meta=json.loads((b/'book.yaml').read_text())
url=meta['repo']+'/tree/'+meta['repoBranch']
def out(*cmd):return sp.check_output(cmd,text=True)
for sample in (False,True):
 ids=['04-loop','08-edit','14-project'] if sample else meta['chapters']
 base='edualc-volume-1-en'+('-preview' if sample else '')
 p=b/'delivery'/(base+'.pdf')
 sp.run(['qpdf','--check',p],check=True)
 assert re.search(r'^\s*2\s+Annotation\s+'+re.escape(url)+'\s*$',out('pdfinfo','-url',p),re.M)
 txt=out('pdftotext','-layout',p,'-')
 pages=txt.rstrip('\n\f').split('\f')
 assert not re.search('[一-龥]',txt)
 for k in meta['chapters']:
  title=json.loads((b/'chapters'/k/'chapter.yaml').read_text())['title']['en']
  flatten=lambda s:re.sub(r'[^a-z0-9]','',s.lower())
  assert flatten(title) in flatten(' '.join(pages[:12])),(k,title)
 epub=p.with_suffix('.epub')
 with zipfile.ZipFile(epub) as z:
  assert z.read('OEBPS/images/cover.png')==(b/'cover.png').read_bytes()
  xmls={n:ET.fromstring(z.read(n)) for n in z.namelist() if n.endswith('.xhtml')}
  assert {n.split('ch-',1)[1][:-6] for n in xmls if '/ch-' in n}==set(ids)
  assert any(e.get('href')==url for n,root in xmls.items() if 'copyright' in n for e in root.iter())
  count=0
  for k in ids:
   en=(b/'chapters'/k/'en/chapter.md').read_text()
   body=''.join(xmls['OEBPS/text/ch-'+k+'.xhtml'].itertext())
   for lang,block in re.findall(r'^```(sh|bash|console|shell|powershell) *\n(.*?)^```',en,re.M|re.S):
    if lang in ('sh','bash'):sp.run(['bash','-n'],input=block,text=True,check=True)
    for line in block.splitlines():
     if not line.strip():continue
     count+=1
     for fmt,s in [('pdf',txt),('epub',body)]:
      assert line.strip() in s,(k,fmt,line)
  if sample:
   guide=''.join(xmls['OEBPS/text/how-to-use.xhtml'].itertext())
   for block in re.findall(r'^```(?:sh|powershell) *\n(.*?)^```',(b/'lab/preview_en.py').read_text().replace(chr(92)*2,chr(92)),re.S|re.M):
    for line in block.splitlines():
     if line.strip():
      assert line.strip() in txt and line.strip() in guide,line
      count+=1
  print(base,len(pages),'pages',len(ids),'chapters',count,'command lines in both formats')
 for f in [p,epub]:print(hashlib.sha256(f.read_bytes()).hexdigest(),f.name)
