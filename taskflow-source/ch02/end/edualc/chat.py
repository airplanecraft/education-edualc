"""Chapter 2. Two requests in one process.
Book: Chapter 2, section 2.1
Run: python lab.py test
"""
import sys
from . import gateway
from .console import run


# region: messages
def build_messages(question):
    return [
        {"role": "system",
         "content": "Explain TaskFlow search in one short sentence."},
        {"role": "user", "content": question},
    ]
# endregion


# region: payload
def make_payload(model, messages):
    return {"model": model, "messages": messages, "stream": False,
            "thinking": {"type": "disabled"}}
# endregion


# region: parse
def read_reply(response):
    if "error" in response:
        raise ValueError(response["error"]["message"])
    choices = response.get("choices", [])
    if not choices:
        raise ValueError("No choices returned.")
    content = choices[0]["message"].get("content")
    if not isinstance(content, str) or not content.strip():
        raise ValueError("No reply text returned.")
    return content
# endregion


# region: reply
def reply(messages):
    payload = make_payload(gateway.config()["model"], messages)
    return read_reply(gateway.send(payload, feature="chat"))
# endregion


# region: dialogue
def dialogue(ask):
    messages = build_messages(input("First question: "))
    first = ask(messages)
    print(first)
    messages.append({"role": "assistant", "content": first})
    messages.append({"role": "user", "content": input("Follow-up: ")})
    print(ask(messages))
# endregion


if __name__ == "__main__":
    run(sys.argv[1:], dialogue, reply, make_payload, read_reply)
