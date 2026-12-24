#!/bin/bash
set -eu
repo=books/edualc
base=$repo/reviews/zh/outline/v7
d=$base/${1:-r2}
python3 "$base/check.py"
python3 "$base/examples.py"
(cd "$d"; shasum -a 256 -c SHA256SUMS)
for file in "$repo"/*.md "$repo"/volume-2/*.md; do cmp "$file" "$d/${file#$repo/}"; done
for name in upper lower; do
  count=14
  if [ "$name" = lower ]; then count=12; fi
  ids=$(python3 -c "print(','.join('ch%02d'%i for i in range(1,$count+1)))")
  node books/tools/scripts/codex-reader.ts outline "$d/SHA256SUMS" "$ids" "$d/$name-beginner.json" "$d/$name-intermediate.json"
done
