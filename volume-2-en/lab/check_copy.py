"""Compare command blocks with both PDF decoders and the EPUB reading order."""
from pathlib import Path
from xml.etree import ElementTree as ET
import subprocess, sys, re, zipfile, json
book = Path(__file__).resolve().parents[1]
def epub(path):
    with zipfile.ZipFile(path) as z:
        opf = ET.fromstring(z.read("OEBPS/content.opf"))
        files = {e.get("id"):e.get("href") for e in opf.findall(".//{*}item")}
        result=[]
        for ref in opf.findall(".//{*}itemref"):
            x=ET.fromstring(z.read("OEBPS/"+files[ref.get("idref")]))
            result.extend("".join(pre.itertext()) for pre in x.findall(".//{*}pre"))
        return "\n".join(result)
def lines(s):
    return [line.strip() for line in s.splitlines() if line.strip()]
def inventory(sample):
    if sample:
        yield 'preview', 'sh', 'python --version\ngit --version'
    else:
        for m in re.finditer(r"^```(sh|bash|powershell|console|text|python) *\n(.*?)\n```",(book/'front/en/how-to-use.md').read_text(),re.S|re.M):
            yield 'front', m[1], m[2]
    for chapter in sorted(book.glob("chapters/*/en/chapter.md")):
        name=chapter.parts[-3]
        if sample and name[:2] not in ("04","11","12"):continue
        for m in re.finditer(r"^```(sh|bash|powershell|console|text|python) *\n(.*?)\n```",chapter.read_text(),re.S|re.M):
            yield name, m[1], m[2]
for sample in ("-preview" in sys.argv[2],):
    stem=Path(sys.argv[2]).with_suffix("")
    sources=list(inventory(sample))
    pdf=stem.with_suffix(".pdf")
    for kind,content in [("poppler",subprocess.check_output(["pdftotext","-layout",pdf,"-"],text=True)),
                         ("pdfkit",subprocess.check_output([sys.argv[1],pdf],text=True)),
                         ("epub",epub(stem.with_suffix(".epub")))]:
        rows=lines(content)
        pos=0
        issues=[]
        for ch,language,block in sources:
            for line in lines(block):
                try:
                    pos=rows.index(line,pos)+1
                except ValueError:
                    issues.append((ch,language,line))
        print(stem.name,kind,len(sources),"blocks",sum(len(lines(s)) for c,l,s in sources),"lines",len(issues),"differences")
        for x in issues:print(*x)
        if issues: raise SystemExit(1)
