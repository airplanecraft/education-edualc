"""Allow narrow readers to wrap long lines without altering copied commands."""
import subprocess,sys,tempfile,zipfile
from pathlib import Path
for path in map(Path,sys.argv[1:]):
    with tempfile.TemporaryDirectory(dir=path.parent) as tmp:
        out=Path(tmp)/path.name
        with zipfile.ZipFile(path) as z,zipfile.ZipFile(out,'w') as target:
            for member in z.infolist():
                content=z.read(member)
                if member.filename=='OEBPS/css/book.css':
                    content+=b'\n@media (max-width: 600px) { pre, pre code, pre .ll, pre .ln, pre code .ln { white-space: pre-wrap !important; overflow-wrap: anywhere; word-wrap: break-word; } }\n'
                target.writestr(member,content)
        subprocess.run(['epubcheck',out],check=True)
        out.replace(path)
