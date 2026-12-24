#!/bin/sh
set -eu
r=$(cd "$(dirname "$0")" && pwd)
a=books/edualc/volume-2-en
plan=books/edualc/volume-2/reviews/publication/zh/01/outline-review.json
(cd "$r" && head -2 seal.txt | shasum -a 256 -c -)
node books/tools/scripts/publication.ts pilot "$plan" "$r/pilot-review.json" "$a/outline.md" \
  "$a/delivery/edualc-volume-2-en-ch01-02.pdf" "$a/delivery/edualc-volume-2-en-ch01-02.epub" \
  "$r/pilot-code.zip"
