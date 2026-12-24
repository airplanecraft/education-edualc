"""Local first draft of the chat exercise.
Book: Chapter 2, section 2.1
Run: python steps.py
"""
# region: fixed
def reply(messages):
    return "I received your question."


def dialogue(ask):
    question = input("First question: ")
    print(ask([question]))
# endregion


if __name__ == "__main__":
    dialogue(reply)
