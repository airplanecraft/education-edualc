#!/bin/bash
set -eu
a=books/edualc/volume-2-en
r=$a/reviews/publication/en
p=$r/pilot/01
o=books/edualc/volume-2/reviews/publication/zh/01/outline-review.json
d=$r/02/snapshot
node books/tools/scripts/publication.ts book "$o" "$p/pilot-review.json" "$r/02/book-review.json" "$a/outline.md" \
 "$a/delivery"/edualc-volume-2-en-ch01-02.{pdf,epub} "$p/pilot-code.zip" \
 "$d"/edualc-volume-2-en.{pdf,epub} "$d"/edualc-volume-2-en-preview.{pdf,epub} "$a/delivery/books-edualc-2.zip"
