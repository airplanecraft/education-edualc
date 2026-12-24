#!/bin/bash
set -euo pipefail
a=books/edualc/volume-2-en
d=$a/delivery/edualc-volume-2-en
tmp=$(mktemp -d)
swiftc "$a/lab/extract.swift" -o "$tmp/readpdf"
node books/tools/src/cli.ts check "$a" --lang en --release
books/mcp/lab/.venv/bin/python "$a/lab/compare_editions.py"
for stem in "$d" "$d-preview"; do
  qpdf --check "$stem.pdf" | tail -2
  pdfinfo "$stem.pdf" | grep Pages
  pdfinfo -url "$stem.pdf" | grep 'https://github.com/airplanecraft/books-edualc-2' | sed -n '1p'
  if pdffonts "$stem.pdf" | grep 'Type 3'; then exit 1; fi
  python3 "$a/lab/check_copy.py" "$tmp/readpdf" "$stem.pdf"
  export MEDIA_DIR=$(mktemp -d "$tmp/epub.XXXXXXXX")
  unzip -qo "$stem.epub" -d "$MEDIA_DIR"
  node "$a/lab/mobile.cjs" | tee "$MEDIA_DIR/width.log" | tail -1
  grep -Eq 'overflow_px \[ [0-9]+, 0, [0-9]+, 0 \]' "$MEDIA_DIR/width.log"
done
python3 - <<'PY'
import subprocess,json,re,zipfile
from pathlib import Path
a=Path("books/edualc/volume-2-en")
for suffix in ('','-preview'):
 stem=a/'delivery'/f'edualc-volume-2-en{suffix}'
 pages=subprocess.check_output(['pdftotext','-layout',stem.with_suffix('.pdf'),'-'],text=True).split('\f')[:-1]
 assert len(pages)<=320
 def norm(s):return re.sub(r'[^a-z0-9]','',s.lower())
 with zipfile.ZipFile(stem.with_suffix('.epub')) as z:
  assert z.read('OEBPS/images/cover.png')==(a/'cover.png').read_bytes()
  body=' '.join(z.read(p).decode() for p in z.namelist() if p.endswith('.xhtml'))
  assert 'https://github.com/airplanecraft/books-edualc-2' in body
  assert not re.search('[\u3400-\u9fff]',body)
  if suffix:
   for key in json.loads((a/'book.yaml').read_text())['chapters']:
    title=json.loads((a/'chapters'/key/'chapter.yaml').read_text())['title']['en']
    assert norm(title) in norm(''.join(pages[2:5])),title
    assert norm(title) in norm(re.sub(r'<[^>]+>','',body)),title
   print('All 14 titles in sample PDF and EPUB')
 print(stem.name,'cover and repo verified')
PY
