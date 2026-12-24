# Edualc · Building a Coding Agent from Scratch

Volume I, chapters 1–14 · Eric W · [Companion repository](https://github.com/airplanecraft/books-edualc/tree/taskflow)

Build a Python assistant that can ask to read a file, verify its request, return evidence and stop. Chapter 4 is read-only. TaskFlow search deliberately includes completed tasks. Explain the bug first.

## Start here

Use Python 3.12 (verified on 3.12.12). The assistant uses the standard library. The packaging exercise includes offline build dependencies. Replace `python` with `python3.12` or `py -3.12` as needed. Each chapter has an independent `start` and `end` directory. Do not run the examples in a directory containing real customer data.

1. [TaskFlow](ch01/) · reproduce the incorrect search results.
2. [Chat](ch02/) · inspect a two-turn conversation.
3. [Tools](ch03/) · validate and dispatch a read request.
4. [Loop](ch04/) · complete the read and ask again.

5. [Trace individual requests and step through a read](ch05/)
6. [Locate the running TaskFlow search implementation](ch06/)
7. [Evaluate one proposal at a time](ch07/)
8. [Review, apply and undo a file edit](ch08/)
9. [Verify fixes against named regression cases](ch09/)
10. [Read scoped project instructions](ch10/)
11. [Inspect, pin and compact request context](ch11/)
12. [Adapt two tool protocols with offline transports](ch12/)
13. [Build and install the Edualc command](ch13/)
14. [Deliver and verify the TaskFlow Today component](ch14/)

Run each example in its own folder. For a quick offline test from the repository root:

```sh
python -m unittest discover -s tests
cd ch04/end
python lab.py test
python -m edualc ask "Read the marker in line"
```

For `python -m edualc.chat --replay` in ch02/end, submit these two lines, one at each prompt:

```text
T1 Login timeout is done. T2 Login button is open. Both match login. Why?
Which of those belongs in my open list?
```

Replay uses a recorded response only for matching input. A script can inspect new local data but cannot demonstrate a new model decision. The recorded request dictionaries show the application input. The gateway also sets max_tokens to 512 and disables thinking. No credentials are included.

## Optional live calls

In a completed folder for chapters 2–4, copy .env.example to .env and set your own DeepSeek key and a positive USD budget. Run `python lab.py check-config` to check local fields only. This release registers deepseek-flash. Requests cost money. Inspect each payload before typing yes. Chapter 4 also asks whether to return a tool result. Only send the bundled practice files. Never commit .env or the .edualc usage directory.

```sh
# ch02/end
python -m edualc.chat --live
# ch03/end
python -m edualc probe --live "Read line to explain the search bug"
# ch04/end
python -m edualc ask --live "Read the marker in line"
```

The teaching budget applies to one process. The gateway estimates cost using peak, uncached rates checked on 2026-12-22, reserves USD 0.0105 per small request, and refuses to continue on missing usage. This is a local estimate, not a provider spending limit. Check [current rates](https://api-docs.deepseek.com/quick_start/pricing) before use. To disable live requests set OFFLINE=1.

## Solutions and provenance

Run solutions from the repository root, e.g. `python solutions/ch01_ex1.py`. Use chapter tags book-v1-taskflow-ch01 through book-v1-taskflow-ch14 for checkpoints. The idea of a small loop separated from its environment was inspired by [mini-swe-agent](https://github.com/SWE-agent/mini-swe-agent). The TaskFlow exercises and implementation were developed independently.

[MIT License](LICENSE) for the example code. Book text and artwork are excluded. See [errata](ERRATA.md).

## Install the completed assistant

The [final project](final/) mirrors the completed Chapter 13 source. It includes a report exercise. The installer does not need an API key. Only use reviewed, disposable lab files. Running a test executes Python code with your account's permissions. These exercises are not a sandbox.

From the repository root, compare the wheel with [the release checksum](releases/SHA256SUMS), then install the local wheel:

```sh
cd ch13/start
python lab.py digest
python -m venv run-env
wheel="../../releases/edualc-1.0.0-py3-none-any.whl"
./run-env/bin/python -m pip install --no-index "$wheel"
python lab.py export-install
```

In PowerShell use `$wheel = "../../releases/edualc-1.0.0-py3-none-any.whl"` and `.\run-env\Scripts\python.exe -m pip install --no-index "$wheel"`. Enter the run environment interpreter path and the wheel path without quotes. Save both output paths. Only open installation records that you created yourself.

To build your own wheel, use the separate build environment described in Chapter 13. The wheels in wheelhouse are unmodified third-party distributions with their own license files. The MIT license applies to the example code, not to those dependencies.

## Your first assignment

Use a fresh copy of [ch14/start](ch14/start/) and run `python lab.py check-start`. Supply your own installation record path and use the absolute Edualc executable it prints. The offline terminal deliberately proposes a faulty first version. Review the full source before approving it. Test approval is separate. Ask for a revision only after observing the failure. Compare with [the reference handoff](ch14/end/) after your own attempt.

Offline script responses are predefined. The second provider is an offline protocol exercise only. Live suggestions require a configured DeepSeek gateway, a budget and approval. Never send private code.
