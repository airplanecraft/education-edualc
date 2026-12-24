"""Implement the marked functions as you work through chapter 2.
Book: Chapter 2, section 2.1
Run: python lab.py test
"""
import sys
from . import gateway
from .console import run


def build_messages(question):
    raise NotImplementedError("Complete section 2.2.")


def make_payload(model, messages):
    raise NotImplementedError("Complete section 2.3.")


def read_reply(response):
    raise NotImplementedError("Complete section 2.3.")


def reply(messages):
    raise NotImplementedError("Complete section 2.1, then 2.3.")


def dialogue(ask):
    raise NotImplementedError("Complete section 2.4.")


if __name__ == "__main__":
    run(sys.argv[1:], dialogue, reply, make_payload, read_reply)
