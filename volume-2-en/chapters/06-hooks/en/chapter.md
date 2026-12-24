## 6.1 Where does a check belong?

A colleague wants to change the desk project's handoff card from `waiting` to `ready`. You have two jobs.

First, make sure the colleague has brought you a card for the desk project. Then read the finished card and see whether it says exactly what the next shift expects. Where would you put the actual write between those two jobs?

Suppose you leave both checks until the end. You discover the card belongs to another project while holding a card you've already changed. Move both checks to the beginning and you get a different problem. You can read the proposed wording and agree to it, but who will read the card that goes back to the desk?

A **tool hook** is a function the caller runs at a particular point in a tool's work. You'll add one before the write and another after it. The second produces a **check report**, a record of which version you examined and what happened when you asked to check it. Someone taking the next shift should be able to pick up the report and decide whether it still applies to the card in front of them.

In your system terminal, open the extracted companion folder and enter `ch06/start`. Run `python lab.py check-start`. Look at the directory it prints and open the file named `hooks.py` there in your editor.

Leave the terminal in that directory. Run `python lab.py demo 6.1` to watch the completed example before making any changes. The first request has a target filename and some new text.

The colleague has left the project name blank. What should the program do with the request? What should it leave on disk?

Find the `card` field at the end of the first line. The program read the card again after the refusal and found `waiting`. A rejection message by itself would tell you only that the caller received an error.

Farther down you'll see a preview and a successful write. These belong to a second request, this time with a project name. Figure 6.1 shows where the person considering that request gets a turn.

```figure id=6.1 src=life
Follow a proposed write from top to bottom. If the operator declines at the second box, which two steps can you cross out?
```

Open `lab.py` and find `initialize`. The demo makes a temporary project directory and writes two files in it. One holds the word `waiting`. The other, `project.toml`, names the project, names the checker and gives the team's rule a version number.

The registered checker name `card` selects one local comparison program supplied with the companion. The person editing the project settings gets to name that checker. The code supplies the instructions it runs. Each new demonstration starts with a fresh card.

Find `preview` in `hooks.py`. Read its arguments as a request you might make at the desk.

“For project desk, change card.txt to ready. When you check it, I expect to read ready.”

The proposed content and the expected value happen to agree. Keep them on separate lines in your notes. Later you'll change just the expectation so that a successful write produces a failed test.

Try passing the request on paper. Put the project, target and new content on one slip. On another, have the reviewer record which directory they're approving and what the card contains now. Keep the card on the desk while the reviewer reads.

Cover the project name on the request and repeat the exchange. The word on the card gives the reviewer no clue which team owns it. The caller can take the request back, fill in the project and try again. The tool has had no reason to lift a pen.

## 6.2 Refuse the wrong target before writing

Two projects can each contain a file called `card.txt`. Even two copies of the desk project can share every line of configuration. To make a preview, first compare the project name on the request with the one registered in the directory you opened.

To use that preview later, you'll also need the location of that particular directory. Listing 6.1 does the first job. Replace the unfinished `before_tool` in your copy of `hooks.py`.

```listing id=6.1 file=ch06/end/hooks.py region=before
```

Read the function down to its first possible refusal. It resolves the root to an absolute path, reads the configuration there and accepts only the registered project and the target name `card.txt`. Next it compares the proposed path with the place that path leads. A file called `card.txt` might be a link to a file somewhere else.

Following such a link could change the destination while leaving the proposed name looking perfectly familiar. The function also checks that the configured checker is the one the lab supplies. When it returns a path, the caller can still decline to write.

What can happen while the preview sits on the reviewer's desk? Imagine you saw `waiting` and somebody else changed it to `edited` before you came back. Run `python lab.py demo 6.2`. Find the refusal mentioning an expired preview.

Locate the later write. Between those two events the caller obtained a fresh preview. Listing 6.2 gives you a way to tell what was on the desk at each visit. Fill in `stamp`.

```listing id=6.2 file=ch06/end/hooks.py region=stamp
```

A digest is a short value calculated from a file's bytes. Store each digest under its filename so you can compare the same file between visits.

The record also identifies the expected text and the version of the fixed checker. If you extend the checker to consult a third file, include that file among its recorded inputs. Otherwise someone could edit it and a later comparison would overlook the edit.

```listing id=6.3 file=ch06/end/hooks.py region=write
```

Complete `write` using Listing 6.3. Call `before_tool` again to get the current target. A declined request returns `declined`. For an approved one, compare the resolved directory and the version record.

Only after both comparisons succeed does the tool write the proposed text. Run `python lab.py test 6.1` and then `python lab.py probe wrong-root`. Read the three refusals in order. Which catches a wrong project name?

Which catches the right name at a different location? Which catches a colleague's intervening edit? This lab assumes a single writer during each call. The changes you are checking for occur between preview and approval.

Keep a second terminal in `ch06/start` for lab commands. In the first terminal run `python` to get the interactive Python prompt.

Enter these lines there, one at a time. This time you control how long the temporary project stays open. You can stop between calls and read the very file the next call will use.

```python
from pathlib import Path
from tempfile import TemporaryDirectory
from lab import initialize
import hooks as h
box = TemporaryDirectory()
root = Path(box.name)
initialize(root)
card = root / "card.txt"
print((root / "project.toml").read_text())
print(card.read_text())
```

Write down the registered project and the current card text. Enter the first line below and keep the final line of the exception message.

Python will offer you a new prompt. Enter the second line there. In a regular script the unhandled exception would end the run before you got to read the card.

```python
h.preview(root, "", "card.txt", "ready", "ready")
print(card.read_text())
```

If the exception says to implement a section, find the last function from your own file in the traceback. Save the missing implementation, then use `import importlib` and `importlib.reload(h)` at the prompt to pick up your edit.

If Python reports a missing file, inspect `root` and `list(root.iterdir())` to locate the directory you initialized. Creating a card in your terminal's working directory would give you a second card to keep track of. Once you see the refusal and the original card, supply the missing project name.

```python
p = h.preview(root, "desk", "card.txt", "ready", "ready")
print(p["target"], p["content"], card.read_text())
```

Label those three values *target*, *proposal* and *current text*. Cover the last one. Does either of the others establish that a write has occurred?

Now act as the colleague who edited the card just before approval came back. At the prompt, Python displays the character count returned by the first line. Read the disk again after the rejected call.

```python
card.write_text("review")
h.write(root, p, True)
print(card.read_text())
```

Approving the same request again would leave the same two versions to compare. Restoring `waiting` by hand would throw away the colleague's edit. Ask whether `review` can now change to `ready`. Prepare a new preview against that starting point and approve it after review.

```python
fresh = h.preview(root, "desk", "card.txt", "ready", "ready")
print(fresh["version"]["files"] == p["version"]["files"])
print(h.write(root, fresh, True), card.read_text())
```

Which file accounts for the difference between the previews? Circle its name, then run the loop. At the interactive prompt, press Return on an empty line after the indented line to finish the loop.

```python
for name, old in p["version"]["files"].items():
    print(name, old == fresh["version"]["files"][name])
```

Now put the approved request on another desk. Give that desk the same registered name, configuration and starting text as the one recorded in `fresh`. Leave the first card alone. Predict both cards' contents after the attempted write, then enter each line separately so you can continue after the exception.

```python
other = root / "neighbor"
other.mkdir()
initialize(other)
(other / "card.txt").write_text("review")
print(h.stamp(other, "ready") == fresh["version"])
h.write(other, fresh, True)
print(card.read_text(), (other / "card.txt").read_text())
```

The stamp comparison succeeds. The proposed directory still belongs to the first desk. If you need to change the neighbor's card, prepare a preview in its directory and get approval for that change.

When diagnosing a refusal like this one, compare the two absolute paths before spending time reading two identical configuration files. Keep the interpreter open. You'll return to the original card to see what an approved test can establish.

## 6.3 Run the approved test after the write

The first card now says `ready`. Draw two boxes on your handoff sheet, one for the write and one for the test. Which one can you fill in from what you've done so far? In the second terminal, run `python lab.py demo 6.3`.

Find the preview line, then read the part following `test:`. Your terminal prints the location of the Python interpreter running the lab.

Read the command as a question about a particular file. The interpreter starts in the project directory. Its fixed comparison program opens `card.txt`, reads the text and compares it with the expected text passed on the command line. When they agree, the program exits with code zero.

A difference produces a nonzero exit code. Someone receiving a pass can tell exactly how much was checked. If the team meant to ask whether the underlying work on the ticket was complete, they'd need evidence from somewhere beyond this one word.

Why put a test command in a write preview? The colleague who agrees to change the card may want to review the command before allowing a program to run. They can also agree to the write and decline the test. A handoff sheet needs room for both answers.

Find the calls to `write` and `after_tool` in `lab.py`. Point to the argument that gives permission for each operation. In the exercise a Boolean stands in for the operator's answer to that request. Seeing a command in a preview tells the operator what they would be authorizing.

```listing id=6.4 file=ch06/end/hooks.py region=after
```

Add `after_tool` from Listing 6.4. Read its first two decisions in order. First it makes a version record for this test request.

When the operator withholds permission, it returns a report marked `untested` right there. Follow the approved path to `subprocess.run`. A subprocess is another program started by the one you are running. Here the new program is a copy of the Python interpreter running a fixed piece of code.

The list gives that interpreter the expected text as a separate argument. Even an expectation containing spaces reaches the comparison as one value. The `cwd` argument chooses the project directory as the place where the checker will look for the card.

Save your edit and run `python lab.py test 6.3` in the second terminal. Look for three test requests following one write. On the first, the operator withheld test permission.

On the second, the operator agreed but the request expected `wrong`. On the third, the operator agreed and expected `ready`. Fill in the two boxes on your sheet for each request.

Compare your entries with the lines labeled `/trace` in the output. That's a label printed by the lab. One `written` serves all three requests because the card stayed put throughout the tests.

Suppose the colleague sees the middle failure and offers to approve the write again. Read back the entry in your write box, the expected text on the failed request and the actual text.

Which item would another write change? If the team asked for `ready` and the test request asked for `wrong`, issue a corrected test request. The original record gives the next shift a reason for the new one.

Return to the interactive interpreter. Your project still exists there, but the interpreter loaded `hooks.py` before you completed the after hook. Reload it while keeping the objects that point to the first desk.

```python
import importlib
importlib.reload(h)
```

Write down the question “Does this card say ready?” Cover the last argument on the first three lines below. Predict the outcomes using just the expected text. Uncover the permission argument and adjust your predictions. Then collect the three reports side by side.

```python
skipped = h.after_tool(root, "ready", False)
failed = h.after_tool(root, "ready!", True)
passed = h.after_tool(root, "ready", True)
print(skipped["status"], failed["status"], passed["status"])
print(repr(card.read_text()), repr(failed["version"]["input"]))
```

The last line uses `repr` to show the strings with quotation marks and make characters such as newlines visible. Try a fresh test request with a newline at the end of the expectation. Leave the card alone. Inspect your expected string with `repr` before allowing the check.

If the comparison fails, should you remove the newline from the expectation or add one to the card? Consult the agreed wording. Trimming both values inside the checker would silently change what this test promises.

Imagine the trace contains just a write and an untested result. Your colleague remembers clicking an approval. Ask them which operation appeared on that request and which card it concerned.

If they approved the change of wording, leave the entry recording that change intact and present a separate test request. If they approved a check for the neighbor's card, show the directory on the new request. In either case the next person can use your two boxes to see what still needs their attention.

## 6.4 Distinguish failure, timeout and an expired report

A failed comparison gives you a reason to inspect the actual and expected strings. A checker can also take longer than its caller is willing to wait. This leaves a different question for the next shift.

Draw a line from the moment the parent program launches the checker to the moment its waiting time runs out. Put a mark where the checker exits. On which side of the deadline must that mark fall for the parent to use the exit code?

```figure id=6.2 src=deadline
Follow the two possible endings. Which program supplies an exit code, and which one sets the deadline for waiting?
```

Run `python lab.py probe timeout` in the second terminal. Find a completed comparison and a timeout in the output and match them to Figure 6.2. The three ordinary requests have a three-second budget when permission allows a check.

The last request uses a zero budget so you can reproduce a timeout locally. On timeout, the caller ends the single checker process and waits for it to finish. There's no tree of children in this exercise.

The card stays where the write left it. You can request permission to run the check again with enough time to finish. Writing the same word a second time would give you no new comparison result.

```figure id=6.3 src=version
Compare the files, expected input and checker against a report. Which part changes when the team edits only the rule number?
```

Take the passed report you kept at the prompt. Could the next shift reuse it after somebody edits the rules? Follow Figure 6.3 into `verify` in `hooks.py`.

This supplied function computes a current stamp and compares it with the stamp on the report. If they're equal, it returns the recorded status. A mismatch gives `expired`.

The lab labels the result of this comparison `/verify`. Verification itself neither writes the card nor starts a new test. An old pass refers to the inputs that the checker saw when it ran.

Try two variations in the `6.4` branch of your own `start/lab.py`. Find the line that changes the rule number in `project.toml`. For the first run, replace that line with `card.write_text("review")` and keep the following verification.

Predict whether the old report will expire. Run `python lab.py test 6.4`. For the second run, remove your card edit, leave both files as they were when the report was made, and change the expectation passed to the final `verify` from `"ready"` to `"waiting"`.

Run the same test again. Identify what differed in each stamp. Restore the original lines in `lab.py` when you've finished.

At the interactive prompt you still have reports for `ready!` and `ready`. Separately record two answers for each. Does the report still apply to this question?

What did the comparison find? Give each report its original expectation first. Then change only the question asked of the passed report.

```python
print(h.verify(root, "ready!", failed))
print(h.verify(root, "ready", passed))
print(h.verify(root, "ready!", passed))
```

A current failure can be worth handing to a colleague. They can use it to find the mismatch you saw.

An expired pass would leave them looking at the result of a different question. When you explain the difference, point to the two expected strings stored in the reports. You didn't have to touch the card to make the third call return a different answer.

Next, change the rules without changing any setting the team would read from them. Save the original bytes, then add a comment to the end of the configuration file. Predict what will happen.

A checker that recorded only parsed settings might treat those versions as identical. One that recorded every byte would see the comment. Which did you build?

```python
rules = root / "project.toml"
old_rules = rules.read_bytes()
rules.write_bytes(old_rules + b"# second review\n")
print(h.verify(root, "ready", passed))
print(repr(card.read_text()))
```

An expired report leaves open whether today's card would pass. Review the new rules and obtain permission for another check. At the prompt, use `h.after_tool(root, "ready", True)` and keep the report in a new variable.

Compare the two reports' entries for `project.toml`, then compare their entries for `card.txt`. Can you explain how the two checks could both pass while the old report expired? Point out the input that changed and the value the checker reads for its comparison.

Suppose the team wants to avoid rerunning a test every time someone corrects a comment. Before changing the implementation, put three possible edits on paper. Change only a comment in the first row, the rule number in the second and the checker name in the third.

If you kept only parsed fields, which fields would you keep? Which change would slip through if you left out the checker identity? Remember that a new checker name also raises the earlier question of which checker the project is allowed to select.

If verification surprises you, leave the temporary directory open. Write down the expectation on the saved report, the one you just supplied and the text on the card. Compare the first two before inspecting files.

Next match the filename sets and compare each digest under its own name. Finally read the checker version. Each step lets you test a specific explanation while the evidence is still available.

Restore the saved bytes in your temporary project, verify the original passed report and close the interpreter. Matching inputs tell you that this check again has the same evidence available. To find out how many edits happened in between, consult the action record.

```python
rules.write_bytes(old_rules)
print(h.verify(root, "ready", passed))
box.cleanup()
exit()
```

Close the listings and rehearse a handoff. Submit a blank project name and read back the untouched card. Correct the project, approve the write and request a test with a deliberately mistaken expectation.

Record which value you would repair and why, then obtain fresh test permission. For a second handoff, change just the rule number and identify the difference that makes the previous report expire. Each exercise has its own companion solution for comparison. In your system terminal, run `python lab.py test all`.

Once the checks pass, run `python lab.py save-part` in `ch06/start` to save your implementation of `hooks.py`. In Chapter 7 the team's rules come from another process. You'll need a record that can identify which rules that process returned.
