"""Change only T3's status and repeat the export search.
Book: Chapter 1, section 1.4
Run: python solutions/ch01_ex2.py
"""
from ch01_ex1 import compare

compare(None, "export", 2, "T3", "T3")
print("The first match alone cannot distinguish a status check from a title-only search.")
