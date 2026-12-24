"""Run from the chapter directory.
Book: Chapter 3, section 3.2
Run: python lab.py test
"""
import json
import sys
from pathlib import Path
from unittest.mock import patch


def call(identifier, arguments, name="read_line"):
    return {"id": identifier, "type": "function",
            "function": {"name": name, "arguments": arguments}}


def check_tools():
    from edualc.tools import dispatch
    good = call("task-A", '{"key":"line"}')
    other = call("task-B", '{"key":"line"}')
    results = dispatch([good, other])
    assert [item["tool_call_id"] for item in results] == ["task-A", "task-B"]
    assert all(item["content"] == Path("taskflow/search.py").read_text() for item in results)
    with patch("pathlib.Path.read_text") as read:
        for bad in [call("b", "{"), call("b", "{}"), call("b", '{"key":"unregistered"}'),
                    call("b", '{"key":"line","extra":1}'), call("b", "{}", "write")]:
            assert dispatch([bad])[0]["content"].startswith("Error:")
        for bad_id in ["task-A", "", None]:
            try:
                dispatch([good, call(bad_id, "{}")])
            except ValueError:
                pass
            else:
                raise AssertionError("Expected invalid id.")
        read.assert_not_called()
    with patch("pathlib.Path.read_text", side_effect=FileNotFoundError):
        assert "missing" in dispatch([good])[0]["content"]
    print("PASS: local reads, call IDs, missing file, and zero reads on rejected calls.")


if __name__ == "__main__":
    command = sys.argv[1:]
    if command == ["test"]:
        check_tools()
    elif command == ["demo"]:
        print(json.dumps(json.loads(Path("edualc/probe.json").read_text()), indent=2))
    elif command == ["check-start"]:
        from edualc import chat
        from edualc.chat import build_messages
        import inspect
        with patch.object(chat.gateway, "config", return_value={"model": "offline"}), patch.object(chat.gateway, "send", return_value={"choices": [{"message": {"content": "ready"}}]}):
            args = ([], []) if "tools" in inspect.signature(chat.reply).parameters else ([],)
            answer = chat.reply(*args)
            assert answer == "ready" or answer == {"content": "ready"}
        assert build_messages("Ready?")[-1]["content"] == "Ready?"
        assert Path("taskflow/search.py").is_file()
        print("Ready: chat messages and taskflow/search.py.")
    elif command == ["check-config"]:
        from edualc import gateway
        raise SystemExit(0 if gateway.check() else 1)
    else:
        raise SystemExit("Choose check-start, check-config, demo, or test.")
