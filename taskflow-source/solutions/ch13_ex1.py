"""Match candidate wheels against a recorded digest.
Book: Chapter 13, section 13.1
Run: python solutions/ch13_ex1.py RECORD CANDIDATE...
"""
import hashlib
import json
import sys
from pathlib import Path


def matches(path, digest):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest() == digest


if __name__ == "__main__":
    expected = json.loads(Path(sys.argv[1]).read_text())["sha256"]
    for candidate in sys.argv[2:]:
        print(candidate, matches(candidate, expected))
