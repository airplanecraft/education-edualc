set -eu
b=books/edualc/volume-2
out="$b/delivery/edualc-volume-2-zh"
python3.12 "$b/lab/meta.py" 14
node books/tools/src/cli.ts check "$b" --lang zh
for format in "$@"; do
  source_dir="$b"
  if [ "$format" = pdf ]; then
    source_dir=$(mktemp -d "$b/../zhprint.XXXXXXXX")
    trap 'rm -rf "$print_dir"' EXIT
    print_dir="$source_dir"
    cp -R "$b/front" "$source_dir/"
    for name in chapters code book.yaml glossary.yaml cover.png cover.zh.png; do
      ln -s "$PWD/$b/$name" "$source_dir/$name"
    done
    printf '\n<style media="print">.toc li { padding-block: 0.19em; }p code:not(pre code) { white-space: nowrap; } body.zh p:has(code) { text-align: start; } p code wbr { display: none; }</style>\n' >> "$source_dir/front/zh/preface.md"
  fi
  node books/tools/src/cli.ts build "$source_dir" --lang zh --format "$format" --out "$out.$format"
done
