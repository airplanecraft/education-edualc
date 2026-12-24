"""Repair, undo and repair a disposable source file.
Book: Chapter 8, section 8.4
Run: python -m unittest discover -s tests -p test_ch08_solutions.py
"""
def redo(editor, old, new):
    editor.preview("update", old, new)
    editor.apply()
    editor.preview_undo()
    editor.apply()
    editor.preview("update", old, new)
    editor.apply()
