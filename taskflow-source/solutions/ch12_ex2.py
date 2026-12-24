"""Capture only the fake credentials supplied to each fake destination.
Book: Chapter 12, section 12.1
Run: python solutions/ch12_ex2.py
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "ch12/end"))
from edualc.providers import adapter, fixture


def destinations():
    seen = []
    secrets = {"DEEPSEEK_API_KEY": "fake-blue", "ANTHROPIC_API_KEY": "fake-green"}
    for profile in ("other", "deepseek"):
        def capture(host, key, body):
            seen.append((host, key))
            return fixture(profile)(host, key, body)
        adapter(profile, "sample", secrets, capture)([dict(role="user", content="Read")], [])
    return seen


if __name__ == "__main__":
    print(destinations())
