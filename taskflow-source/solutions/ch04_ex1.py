"""Run in ch04/end: python ../../solutions/ch04_ex1.py
Book: Chapter 4, section 4.1
Run: python solutions/ch04_ex1.py
"""
from pathlib import Path
import sys
import os
chapter = Path(__file__).resolve().parents[1] / "ch04/end"
os.chdir(chapter)
sys.path.insert(0, str(chapter))
from check_loop import check
check()
