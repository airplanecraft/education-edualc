"""Compare the reviewed old and fixed implementations with a new case.
Book: Chapter 9, section 9.1
Run: python solutions/ch09_ex1.py
"""
from pathlib import Path
import shutil
import sys
import tempfile

CHAPTER = Path(__file__).resolve().parents[1] / "ch09/end"
sys.path.insert(0, str(CHAPTER))
from edualc.edit import Editor
from edualc.edit_menu import OLD, NEW
from edualc.runner import allowed, verify

CASE = """
    def test_repeated_title(self):
        tasks = [{"id":"M1", "title":"Mail", "status":"done"},
                 {"id":"M2", "title":"Mail", "status":"open"}]
        self.assertEqual(search(tasks, "MAIL"), ["M2"])
"""


def compare(approve):
    required = ["test_search.SearchTests.test_" + n for n in
                ("open_export", "no_match", "keep_input_order", "hide_done_login", "repeated_title")]
    with tempfile.TemporaryDirectory() as name:
        root = Path(name)
        for filename in ("checks/test_search.py", "taskflow/search.py", "taskflow/tasks.json"):
            destination = root / filename
            destination.parent.mkdir(exist_ok=True)
            shutil.copyfile(CHAPTER / "old" / filename, destination)
        with (root / "checks/test_search.py").open("a", encoding="utf-8") as stream:
            stream.write(CASE)
        if not approve("Run reviewed checks on the old exercise?"):
            return [], False, False
        before = verify(root, required)
        editor = Editor(root / "taskflow", "search.py")
        if not approve(editor.preview("update", OLD, NEW)):
            return before["failed"], False, False
        editor.apply()
        if not approve("Run reviewed checks on the edited exercise?"):
            return before["failed"], False, False
        after = verify(root, required)
        return before["failed"], after["ok"], allowed(root, required, before, after["run_id"])


if __name__ == "__main__":
    def confirm(diff):
        print(diff)
        return input("Approve? [yes/no] ") == "yes"

    print(compare(confirm))
