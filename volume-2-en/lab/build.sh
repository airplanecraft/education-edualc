#!/bin/sh
set -eu
a=books/edualc/volume-2-en
d=$a/delivery/edualc-volume-2-en
python3 "$a/lab/proof_en.py" 14 "$a/delivery" --check-only
node books/tools/src/cli.ts check "$a" --lang en --release
for fmt in pdf epub; do
  node books/tools/src/cli.ts build "$a" --lang en --format "$fmt" --out "$d.$fmt"
done
python3 "$a/lab/sample.py"
python3 "$a/lab/wrap_epub.py" "$d.epub" "$d-preview.epub"
