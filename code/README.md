# Edualc · Building a Coding Agent from Scratch

Volume I, pilot chapters 1–4 · Eric W · [Companion repository](https://github.com/airplanecraft/books-edualc)

Build a Python assistant that can ask to read a file, verify its request, return evidence and stop. Chapter 4 is read-only. The ticket desk deliberately calls A10 before A2. Explain the bug first.

## Start here

Use Python 3.12 (verified on 3.12.12). All chapter examples use the standard library. Replace `python` with `python3.12` or `py -3.12` as needed. Each chapter has an independent `start` and `end` directory. Do not run the examples in a directory containing real customer data.

1. [Ticket desk](ch01/) · reproduce the wrong order.
2. [Chat](ch02/) · inspect a two-turn conversation.
3. [Tools](ch03/) · validate and dispatch a read request.
4. [Loop](ch04/) · complete the read and ask again.

Run each example in its own folder. For a quick offline test from the repository root:

```sh
python -m unittest discover -s tests
cd ch04/end
python lab.py test
python -m edualc ask "Read the marker in line"
```

For `python -m edualc.chat --replay` in ch02/end, submit these two lines, one at each prompt:

```text
Why does A10 come before A2 when the tickets are sorted as text?
What if we compare the numbers on those same two tickets?
```

Replay uses a recorded response only for matching input. A script can inspect new local data but cannot demonstrate a new model decision. The recorded request dictionaries show the application input. The gateway also sets max_tokens to 512 and disables thinking. No credentials are included.

## Optional live calls

In a completed folder for chapters 2–4, copy .env.example to .env and set your own DeepSeek key and a positive USD budget. Run `python lab.py check-config` to check local fields only. This release registers deepseek-flash. Requests cost money. Inspect each payload before typing yes. Chapter 4 also asks whether to return a tool result. Only send the bundled practice files. Never commit .env or the .edualc usage directory.

```sh
# ch02/end
python -m edualc.chat --live
# ch03/end
python -m edualc probe --live "Read line to explain the ticket order"
# ch04/end
python -m edualc ask --live "Read the marker in line"
```

The teaching budget applies to one process. The gateway estimates cost using peak, uncached rates checked on 2026-12-22, reserves USD 0.0105 per small request, and refuses to continue on missing usage. This is a local estimate, not a provider spending limit. Check [current rates](https://api-docs.deepseek.com/quick_start/pricing) before use. To disable live requests set OFFLINE=1.

## Solutions and provenance

Run solutions from the repository root, e.g. `python solutions/ch01_ex1.py`. Use chapter tags book-v1-ch01 through book-v1-ch04 for checkpoints. The idea of a small loop separated from its environment was inspired by [mini-swe-agent](https://github.com/SWE-agent/mini-swe-agent). The ticket exercises and implementation were developed independently.

[MIT License](LICENSE) for the example code. Book text and artwork are excluded. See [errata](ERRATA.md).
