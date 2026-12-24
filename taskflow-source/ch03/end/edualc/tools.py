"""Read the one file registered for the TaskFlow exercise.
Book: Chapter 3, section 3.2
Run: python lab.py test
"""
import json
from pathlib import Path

# region: declaration
TOOLS = [{
    "type": "function",
    "function": {
        "name": "read_line",
        "description": "Read the local TaskFlow search function.",
        "parameters": {
            "type": "object",
            "properties": {"key": {"type": "string", "enum": ["line"]}},
            "required": ["key"],
            "additionalProperties": False,
        },
    },
}]

# endregion

# region: read
def read_line(key):
    if key != "line":
        return "Error: unknown file key."
    try:
        return Path("taskflow/search.py").read_text(encoding="utf-8")
    except FileNotFoundError:
        return "Error: taskflow/search.py is missing."

# endregion

# region: execute
def execute(call):
    function = call.get("function")
    registry = {"read_line": read_line}
    if not isinstance(function, dict) or function.get("name") != "read_line":
        return "Error: unknown tool."
    try:
        arguments = json.loads(function["arguments"])
    except (KeyError, ValueError, TypeError):
        return "Error: invalid JSON arguments."
    if not isinstance(arguments, dict) or set(arguments) != {"key"}:
        return "Error: expected exactly one argument named key."
    handler = registry[function["name"]]
    return handler(arguments["key"])

# endregion

# region: dispatch
def dispatch(calls):
    seen = set()
    for call in calls:
        identifier = call.get("id") if isinstance(call, dict) else None
        valid = isinstance(identifier, str) and identifier.strip()
        if not valid or identifier in seen:
            raise ValueError("Each call needs a distinct, nonempty id.")
        seen.add(identifier)

    return [
        {"role": "tool", "tool_call_id": call["id"], "content": execute(call)}
        for call in calls
    ]
# endregion
