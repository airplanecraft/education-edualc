"""Offline exercises and checks for chapter 2.
Book: Chapter 2, section 2.2
Run: python lab.py test
"""
import json
import sys
from copy import deepcopy
from unittest.mock import patch
from edualc import chat, gateway
from edualc.console import recording


def test():
    captured = []
    def send(payload, feature):
        captured.append(deepcopy(payload))
        assert feature == "chat"
        return {"choices": [{"message": {"content": f"reply-{len(captured)}"}}]}
    with patch.object(gateway, "config", return_value={"model": "fixture"}), patch.object(gateway, "send", send), patch("builtins.input", side_effect=["first", "next"]):
        chat.dialogue(chat.reply)
    assert len(captured) == 2
    assert captured[1]["messages"] == captured[0]["messages"] + [
        {"role": "assistant", "content": "reply-1"}, {"role": "user", "content": "next"}]
    for response in [{"error": {"message": "Denied"}}, {"choices": []}]:
        try:
            chat.read_reply(response)
        except ValueError:
            continue
        raise AssertionError("Expected a visible error.")
    print("PASS: two requests, actual first reply, and error handling.")


def main(command):
    if command == "check-start":
        print("Chapter 02: two-turn chat.")
    elif command == "demo":
        for turn in recording():
            print(json.dumps(turn, indent=2, ensure_ascii=False))
    elif command == "inspect":
        messages = chat.build_messages(input("First question: "))
        messages.append({"role": "assistant", "content": "Local example reply."})
        messages.append({"role": "user", "content": input("Follow-up: ")})
        print(json.dumps(messages, ensure_ascii=False, indent=2))
    elif command == "test":
        test()
    elif command == "check-config":
        raise SystemExit(0 if gateway.check() else 1)
    else:
        raise SystemExit("Choose check-start, demo, inspect, test, or check-config.")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) == 2 else "")
