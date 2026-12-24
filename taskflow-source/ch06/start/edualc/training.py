"""Extend the learning terminal with local exercises.
Book: Chapter 6, section 6.3
Run: python -m edualc --learn
"""
from pathlib import Path
from contextlib import redirect_stdout
from io import StringIO
from .inspector import Session, learn
from .search import locate


def lookup():
    out = StringIO()
    with redirect_stdout(out):
        locate(Path("taskflow"))
    return out.getvalue().strip()


class Workshop(Session):
    def __init__(self, live=False):
        super().__init__(live)
        self.local = {}
        # setup

    def handle(self, line, commands=None):
        if self.active:
            return super().handle(line, commands)
        if line == "Locate lower" and self.profile == "script":
            self.turn += 1
            for row in lookup().splitlines():
                self.event("script", 0, detail=row)
            return "\n".join(event[-1] for event in self.events if event[1] == self.turn)
        return super().handle(line, commands)


def start(live=False):
    learn(session=Workshop(live))
