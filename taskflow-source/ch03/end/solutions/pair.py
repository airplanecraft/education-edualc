"""Check the chapter exercise.
Book: Chapter 3, section 3.1
Run: python lab.py test
"""
def in_request_order(calls, results):
    by_id = {result["tool_call_id"]: result for result in results}
    return [by_id[call["id"]]["content"] for call in calls]
