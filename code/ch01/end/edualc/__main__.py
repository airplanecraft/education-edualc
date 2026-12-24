"""Route commands for this chapter.
Book: Chapter 1, section 1.1
Run: python lab.py test
"""
import argparse
from .demo import investigate

parser = argparse.ArgumentParser()
parser.add_argument("command", choices=["demo"])
parser.parse_args()
investigate()
