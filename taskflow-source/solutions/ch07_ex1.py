"""Observe a request without an approver.
Book: Chapter 7, section 7.3
Run: python -m unittest discover -s tests -p test_ch07_solutions.py
"""
def unattended(policy, proposal):
    writes = []
    decision = policy.run(proposal, writes.append)
    return decision, writes
