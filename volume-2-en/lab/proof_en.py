"""Build a local reading proof without changing the bilingual book manifest."""
import argparse
import json
from pathlib import Path
import subprocess
import tempfile

book = Path(__file__).resolve().parents[1]
cli = book.parents[1] / 'tools/src/cli.ts'
parser = argparse.ArgumentParser()
parser.add_argument('count', type=int, choices=range(1, 15))
parser.add_argument('out', type=Path)
parser.add_argument('--check-only', action='store_true')
args = parser.parse_args()
manifest = json.loads((book / 'book.yaml').read_text())
chapters = manifest['chapters'] + manifest['plannedChapters']
manifest['chapters'] = chapters[:args.count]
manifest['plannedChapters'] = chapters[args.count:]
for key in manifest['chapters']:
    folder = book / 'chapters' / key
    if not json.loads((folder / 'chapter.yaml').read_text())['title'].get('en'):
        raise SystemExit(f'Missing English title for {key}')
    for name in ('chapter.md', 'quiz.yaml', 'exercises.yaml'):
        source = folder / 'en' / name
        if not source.is_file() or not source.read_text().strip():
            raise SystemExit(f'Missing English source: {source}')
terms = json.loads((book / 'glossary.yaml').read_text())
with tempfile.TemporaryDirectory(dir=book.parent) as path:
    proof = Path(path)
    for name in ('chapters', 'code', 'front', 'cover.png', 'cover.zh.png'):
        (proof / name).symlink_to(book / name)
    (proof / 'book.yaml').write_text(json.dumps(manifest, ensure_ascii=False))
    (proof / 'glossary.yaml').write_text(json.dumps(
        [t for t in terms if t['introducedIn'] in manifest['chapters']], ensure_ascii=False))
    subprocess.run(['node', cli, 'check', proof, '--lang', 'en'], check=True)
    if not args.check_only:
        args.out.mkdir(parents=True, exist_ok=True)
        for fmt in ('pdf', 'epub'):
            subprocess.run(['node', cli, 'build', proof, '--lang', 'en', '--format', fmt,
                            '--out', args.out / f'edualc-volume-2-en-ch01-{args.count:02}.{fmt}'], check=True)
