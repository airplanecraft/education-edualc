"""Choose the next action from a verification record.
Book: Chapter 9, section 9.1
Run: python solutions/ch09_ex2.py
"""


def next_action(status, count, missing):
    if status == "timeout":
        return "inspect the slow check"
    if count == 0:
        return "inspect discovery"
    if missing:
        return "restore the required case and rerun"
    return "inspect the complete report"


if __name__ == "__main__":
    for row in [("finished", 1, ["case"]), ("timeout", 0, []), ("finished", 0, ["case"])]:
        print(next_action(*row))
