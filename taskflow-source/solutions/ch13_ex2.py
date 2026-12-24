"""Check that the first task follows argument order.
Book: Chapter 13, section 13.1
Run: python solutions/ch13_ex2.py PATH_TO_REPORT
"""
import subprocess
import sys


def check(script):
    for args in (["T8", "T3"], ["T3", "T8"]):
        result = subprocess.run([sys.executable, script, *args], capture_output=True,
                                text=True, timeout=4)
        if result.returncode or result.stdout != args[0] + "\n":
            return False
    return True


if __name__ == "__main__":
    raise SystemExit(0 if check(sys.argv[1]) else 1)
