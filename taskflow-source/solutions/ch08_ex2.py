"""Exercise a conflict between preview and approval.
Book: Chapter 8, section 8.4
Run: python -m unittest discover -s tests -p test_ch08_solutions.py
"""
def conflict(editor, old, new):
    editor.preview("update", old, new)
    with editor.path.open("a", encoding="utf8") as stream:
        stream.write("# reader edit\n")
    try:
        editor.apply()
    except ValueError as error:
        return str(error)
    raise AssertionError("Expected stale preview to fail")
