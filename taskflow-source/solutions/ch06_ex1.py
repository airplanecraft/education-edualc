"""Print every matching line in a fixed list of ordinary exercise files.
Book: Chapter 6, section 6.3
Run: python -m unittest discover -s tests -p test_ch06_solutions.py
"""
from pathlib import Path


def candidates(root):
    # The caller passes the parent of sample, so displayed paths include sample/.
    names = ("sample/search.py", "sample/notes.txt")
    return [(name, number) for name in names
            for number, line in enumerate((root / name).read_text(encoding="utf8").splitlines(), 1)
            if "lower" in line]


if __name__ == "__main__":
    from tempfile import TemporaryDirectory
    with TemporaryDirectory() as folder:
        root = Path(folder)
        (root / "sample").mkdir()
        for filename in ("search.py", "notes.txt"):
            (root / "sample" / filename).write_text("title.lower()", encoding="utf8")
        print(candidates(root))
