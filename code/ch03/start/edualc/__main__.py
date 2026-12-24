"""Route commands for this chapter.
Book: Chapter 3, section 3.1
Run: python lab.py test
"""
import json
import sys
from pathlib import Path
from .chat import build_messages, read_reply, reply
from .tools import TOOLS, dispatch


def probe(args):
    if args == ["--replay"]:
        path = Path(__file__).with_name("probe.json")
        turn = json.loads(path.read_text(encoding="utf-8"))
        message = read_reply(turn["response"])
    elif len(args) == 2 and args[0] == "--live":
        message = reply(build_messages(args[1]), TOOLS)
    else:
        raise ValueError('Use probe --replay or probe --live "question".')
    print(json.dumps(message, ensure_ascii=False, indent=2))
    calls = message.get("tool_calls", [])
    if not calls:
        print("No tool requested. No file read.")
    for result in dispatch(calls):
        print(json.dumps(result, ensure_ascii=False))


if __name__ == "__main__":
    try:
        if sys.argv[1:2] != ["probe"]:
            raise ValueError("Choose probe.")
        probe(sys.argv[2:])
    except (OSError, ValueError) as error:
        raise SystemExit(str(error))
