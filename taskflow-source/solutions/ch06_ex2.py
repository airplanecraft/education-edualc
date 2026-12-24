"""Compare the imported module with candidate paths after running the example.
Book: Chapter 6, section 6.3
Run: python -m unittest discover -s tests -p test_ch06_solutions.py
"""
def executed_candidate(paths, module):
    from pathlib import Path
    actual = Path(module.__file__).resolve()
    return next(path for path in paths if path.resolve() == actual)


if __name__ == "__main__":
    from pathlib import Path
    import sys
    chapter = Path(__file__).resolve().parents[1] / "ch06/end"
    sys.path.insert(0, str(chapter))
    from taskflow import main
    main.demo()
    root = chapter / "taskflow"
    files = [root / "legacy/search.py", root / "search.py"]
    for order in (files, reversed(files)):
        print(executed_candidate(order, main.search).relative_to(root))
