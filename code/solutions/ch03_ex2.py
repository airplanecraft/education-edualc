"""From ch03/end: python ../../solutions/ch03_ex2.py
Book: Chapter 3, section 3.1
Run: python solutions/ch03_ex2.py
"""
from ch03_ex1 import FILES, install, request, tools


def in_request_order(calls, results):
    by_id = {result["tool_call_id"]: result for result in results}
    return [by_id[call["id"]]["content"] for call in calls]


if __name__ == "__main__":
    install()
    calls = [request("A", '{"key":"line"}'), request("B", '{"key":"rules"}')]
    backwards = tools.dispatch(calls)[::-1]
    actual = in_request_order(calls, backwards)
    assert actual == [FILES[key].read_text(encoding="utf-8") for key in ["line", "rules"]]
    assert backwards[0]["content"] != actual[0]
    for item, content in zip(calls, actual):
        print(item["id"], content, end="")
