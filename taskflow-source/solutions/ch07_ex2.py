"""Check every field of a proposal.
Book: Chapter 7, section 7.3
Run: python -m unittest discover -s tests -p test_ch07_solutions.py
"""
def approve_exact(expected):
    def answer(current):
        return current == expected
    return answer
