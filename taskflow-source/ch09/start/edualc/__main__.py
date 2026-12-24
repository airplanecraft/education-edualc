"""Route commands for this chapter.
Book: Chapter 4, section 4.1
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
        if sys.argv[1:] in (["--learn"], ["--learn", "--live"]):
            from .training import start as learn
            learn(live="--live" in sys.argv)
        elif sys.argv[1:] == ["ask", "Locate lower"]:
            from .training import lookup
            print(lookup())
        elif sys.argv[1:2] == ["plan"] and len(sys.argv) == 3:
            from .policy import plan_text
            print(plan_text(sys.argv[2]))
        elif sys.argv[1:2] == ["fix"] and len(sys.argv) == 3:
            from .edit import fix
            fix(sys.argv[2])
        elif sys.argv[1:2] == ["ask"]:
            from .loop import run, scripted
            live = sys.argv[2:3] == ["--live"]
            args = sys.argv[3:] if live else sys.argv[2:]
            if len(args) != 1 or not args[0].strip():
                raise ValueError("Give one quoted question.")
            confirm = lambda results: input("Send these results? [y/N] ").lower() == "y"
            def ask_reply(messages, tools):
                return reply(messages, tools, feature="ask")

            outcome = run(args[0], ask_reply, confirm) if live else run(args[0], scripted)
            print(*outcome, sep=" | ")
        else:
            probe(sys.argv[2:])
    except (OSError, ValueError) as error:
        raise SystemExit(str(error))
