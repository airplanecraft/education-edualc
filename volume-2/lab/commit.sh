set -eu
cd "$(dirname "$0")/../code"
for i in "$@"; do
    key=$(printf 'ch%02d' "$i")
    python3.12 ../lab/prepare.py "$i"
    ../../../mcp/lab/.venv/bin/python ../lab/validate.py "$key"
    git add parts.py modules.json "$key" solutions/"$key"*.py tests/test_"$key"*.py
    git diff --cached --check
    if git diff --cached --name-only |grep -E '(^|/)(\.env|\.binding|\.git/|\.practice|__pycache__|my-build|\.venv)'; then exit 1; fi
    git commit -qm "Add $key: $(head -1 "$key/README.md"|cut -c3-)"
    git tag "book-v2-$key"
    git log -1 --oneline
done
