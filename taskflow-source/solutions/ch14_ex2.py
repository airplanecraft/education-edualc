"""Check both stable order and completed task filtering.
Book: Chapter 14, section 14.3
Run: python -m unittest discover -s tests -p test_ch14_solutions.py
"""


def accepts(today):
    prefix = ["T5:open:1", "T1:done:1"]
    tail = ["T8:open:2", "T3:open:2"]
    return (today(prefix + tail) == ["T5", "T8", "T3"] and
            today(prefix + tail[::-1]) == ["T5", "T3", "T8"])
