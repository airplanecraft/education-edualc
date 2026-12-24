"""Local counterexample for section 10.1. No product imports or API calls."""


def run(clear, fault):
    history, events = [], []
    for i, question in enumerate(("Next ticket, preserve prefix", "Next ticket")):
        if fault == "reset" or (i and clear and fault != "noop"):
            history.clear()
        history.append(("user", question))
        shown = [text for role, text in history if role == "user"]
        events.append(shown[-1:] if fault == "last_only" else shown)
        history.append(("assistant", "A2"))
    return events


def passed(fault):
    for clear, expected in ((False, [1, 2]), (True, [1, 1])):
        events = run(clear, fault)
        if list(map(len, events)) != expected:
            return False
        if ["preserve prefix" in " ".join(event) for event in events] != [True, not clear]:
            return False
    return True


for fault in ("none", "reset", "noop", "last_only"):
    result = passed(fault)
    assert result == (fault == "none")
    print(fault, "accepted" if result else "rejected")
