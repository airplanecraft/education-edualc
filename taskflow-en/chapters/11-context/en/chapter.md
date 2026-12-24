## 11.1 Find the evidence behind an answer

In Chapter 10 you asked a question, cleared the session, and asked another. Could you tell from the answer alone whether the assistant still had your formatting convention? The default format might already include task IDs. This time you’ll check exactly what the program sent with each question.

Start with two pieces of material. One is a TaskFlow test log with a long run of passes and a failure on the very last line. The other is the convention you used in Chapter 10 for reporting results.

Ask about the convention first and the failure second. The program assembles each request separately. Both requests draw on the same material. Which parts make it into each one?

Open a terminal at the root of the companion repository and enter the finished chapter directory. The responder here is a Python function you can inspect. It reads the assembled messages, finds a content block containing FAIL, and returns its last line. You can run the experiment offline.

```sh
cd ch11/end
python lab.py inspect
```

Find two things in the recording. Which case does the second answer identify? Which message roles appear in the request that supplied that case number?

On a narrow screen, start at the line beginning with 2. One message list may wrap over several screen lines.

```output trace=inspect.json
```

Two identifiers share this output. The sample file assigns case-17 to a test. The program assigns 2 to the second request in this process.

When you quit and start again, event numbering starts over. If all you write down is 2, tomorrow you have no way to reconstruct the messages associated with it.

Try the same comparison yourself. Stay in the directory containing lab.py and start a learning session from the terminal.

```sh
python -m edualc --learn
```

Enter the next three lines at the program's own prompt. After the first two, predict which request contains the formatting convention. Enter the third to check.

```text
Review convention
Review failure
/context inspect
```

Locate “Use case IDs.” in the first request's user messages. Now read the corresponding position in the second. The log occupies that slot, including the failure line that didn't fit the first time.

Find convention in the second event's omitted list. Together these observations explain how the responder can know the failed case number and still lack the instruction governing how to report it.

Picture the records in Figure 11.1 as two dated packing slips. Changing the contents of the second shipment should leave the first slip legible exactly as it was. The analogy describes when the program saves a record. What you can read on each slip depends on the fields the display allows.

```figure id=11.1 src=snapshot
Follow each request to its own record. The first still describes the first submission when you inspect the second.
```

A **request snapshot** is the independent display record saved at submission. Find the list and dictionary branches in Listing 11.1. The outer list contains message dictionaries.

Each message's content field can hold another list, this one containing dictionaries for individual blocks. The copy function checks what it has reached at each level before descending again.

```listing id=11.1 file=ch11/end/edualc/context.py region=snapshot
```

Why would messages.copy() give the wrong result? Two outer lists would still point to the same inner block. Change one word by following either pointer and both views show the edit.

Leave the learning session and run the following test in the same directory. It copies a message, changes the original block's text, and also checks whether the value of an unfamiliar field slipped into the snapshot.

```sh
python -m unittest test_context.Context.test_copy
```

When reading the test, distinguish two places that record omissions. Inside a message, [omitted] means the display withheld a field even though the real request could contain it. Beside the event, the omitted list names groups dropped during assembly.

The first tells you what a person inspecting the request can see. The second tells you which material the responder had available. Check both before diagnosing a wrong answer.

This display allowlist serves the book's fixed practice materials. A field named text could still hold something private. A program that accepts real files needs the permission and preview steps you already built. In this exercise the reader opens a fixed companion file, and the command takes no arbitrary path.

## 11.2 Decide what gets the remaining space

Imagine assembling a folder with room for the question, its rules, and the receipt for work already done. How much of the old log can you add while keeping all three? Separate what must travel together before measuring anything optional. For this experiment you can reproduce the measurement yourself by counting characters in the serialized request.

The **reply reserve** is the allowance you set aside for an answer before deciding how much input will fit. Start at the last row of Figure 11.2 and work upward. Could you add that optional diagnostic and still accommodate everything above it?

```figure id=11.2 src=reserve
Deduct the reply allowance, keep the task and the complete call, then try optional material in the space left over.
```

In Listing 11.2 the caller builds required. For an ordinary question, the system rule comes first and the current question last. If the answer depends on a completed action, include the call and its matching receipt together before the question, in the order they occurred. The packer keeps the question last even as it tries optional groups.

```listing id=11.2 file=ch11/end/edualc/context.py region=pack
```

Trace one decision. Encode the rule and question as compact JSON, count the characters, and add the reserve. Equality with the limit is acceptable.

Exceeding it raises an error. Insert the entire first optional log group and count again. If it fails, record its name and try the next group. A short formatting convention can still fit after a much larger log has been passed over.

This ruler counts the quotation marks, brackets, and escapes for embedded newlines. Counting visible characters in the raw file gives a different number. A real model measures tokens under the rules of its protocol and tokenizer.

Here the character count lets you reproduce a selection decision. It cannot predict a bill.

Start a fresh learning session. Pin convention and request the same failure review. Before pressing Enter, predict whether the responder will still be able to cite a failed case when it gives the format instruction first choice of space.

```text
/context pin convention
Review failure
/context inspect
```

Look for “Use case IDs.” and then FAIL. Explain the missing evidence from what the snapshot shows. Pinning moves a group to the front of the optional candidates.

Even the first group can exceed the entire remaining allowance. Try /context pin payroll to see which names the command accepts. The response lists the choices without adding a request event.

Remove convention and ask the same question. Inspect both records. Removal changes how the next request is built. You can still read what the earlier one contained.

```text
/context remove convention
Review failure
/context inspect
```

When should assembly stop? Suppose a call asked to read case-17 and its receipt reported failure. Dropping the call loses the connection between action and result.

Dropping just the receipt makes completed work appear pending. If the required group is too large, ask for a narrower task. The second exercise tests this boundary with a single character.

### Measure an exact fit

Leave the learning session and run python in the same directory. At the three greater-than signs, enter the code below. Keep this interpreter open for the next experiments so its variables stay available.

```python
from edualc.context import msg, chars, pack
task = msg("user", "Which case failed?")
rule = msg("system", "Keep case IDs.")
required = [rule, task]
log = ("log", [msg("user", "FAIL case-17")])
both = [rule, *log[1], task]
edge = chars(both) + 60
print(pack(required, [log], edge, 60))
```

Read the result from right to left. The final list contains names of groups that failed to fit. For an exact fit it should be empty.

In the selected messages, locate the rule at the beginning and the current question at the end. Between them sits the one optional group admitted on this run.

Keep the input, ordering, and reserve fixed. Predict what happens one character below the limit. Does the failure record lose one character, or does the whole log disappear?

Replace edge with edge - 1 in the last call and print again. Cover the omitted list and decide from the body before checking the group name.

The two limits differ by one character, yet the payloads differ by an entire record. Look back at candidate in Listing 11.2. It constructs the list as if the entire group had entered, then measures that candidate. If the check fails, the previous selection stands intact.

Can you recover the missing group without increasing the limit? Build a fresh required list with the same question and a rule missing its final period. Leave the original required alone for later experiments.

Repeat the smaller-limit call using your new list. Removing one English period in the same encoding lets you observe exactly where the decision changes.

This edit tests the calculation. The program has no authority to shorten a real rule just to recover a log. Repeated user explanations might be shortened, or the user could agree to split a large question. The authority to set the rule stays where the previous chapter placed it.

### Keep the receipt with its call

Consider a tool loop. The assistant requests a read and the program sends back a result. Suppose you trim history to the last two messages and the first surviving message is the receipt. Its identifier survives, but the request no longer shows who issued the corresponding call or what action it represented.

In the example below, find read-7 in both the call and the receipt. Follow their order in fixed, the list passed as required. Locate the line that sets the limit.

Before reading the ending, predict both outcomes. Where will read-7 appear twice when the messages fit exactly? Does execution even reach that print statement one character below it?

Test a smaller example in the interpreter you kept open. You can represent a completed read with a fixed identifier without opening a file. After recording your prediction, enter the following.

```python
call = {"role": "assistant", "tool_calls": [{"id": "read-7"}]}
receipt = {"role": "tool", "tool_call_id": "read-7", "content": "FAIL case-17"}
fixed = [rule, call, receipt, task]
print(pack(fixed, [], chars(fixed) + 60, 60))
```

Change the added allowance from sixty to fifty-nine while keeping the final argument at sixty. There are no optional groups to discard. Read the last line of the exception when the interpreter returns to its prompt.

Assembly stopped early enough for you to narrow the question. Catching the error and sending a cached request would risk answering the user's previous question.

A pending action is a different situation. Before execution there is a call and no receipt. Resume the permission or refusal step for that action.

Inventing a receipt to make a pair would misrepresent what happened. This trimming experiment assumes a completed read with two messages documenting one event.

### Compare orders when both groups fit

Make a controlled comparison in the same interpreter. One group supplies the failure line and the other the convention. Give both enough space.

What changes when you reverse their priority? Record the names present in one column and the message order in another.

```python
fmt = ("convention", [msg("user", "Use case IDs.")])
space = chars([rule, *log[1], *fmt[1], task]) + 60
for order in ([log, fmt], [fmt, log]):
    selected, omitted = pack(required, order, space, 60)
    print([m["content"][0]["text"] for m in selected], omitted)
```

Compare the two omitted lists, then read the middle of each sequence. Both requests can cite the case number, but the format instruction can occupy a different position. If the group names alone seem sufficient to establish identical requests, ask what text immediately precedes the failure line. Answering that requires inspecting the order.

Replace space with edge, the earlier allowance for the log. Print both sequences again. Does the first candidate survive?

If one group exceeds even the full allowance, it yields to a shorter candidate regardless of priority. Try lengthening the convention. Change one thing per run so you can attribute the difference to order or size.

Enter quit() to return to the terminal. These temporary inputs disappear with the interpreter. The sample file still contains its original lines. Return to the learning session for a case that changing priority alone cannot solve.

## 11.3 Replace a long log with one verifiable line

Keeping the failure record cost you the output convention. Most of the log repeats a passing result. If the question asks only which case failed on the last line, keep that line and enough information to retrieve its source. The saved space can accommodate the convention.

Run `python -m edualc --learn` in the terminal to start a fresh session with default selection settings. Ask the first question and record its answer. Enable compaction and ask exactly the same question again.

```text
Review failure
/context compact
Review failure
/context diff
/context inspect
```

Find the newly admitted group in the diff. In the second inspected request, locate the @ sign. Before it are the filename and line number.

After it is a short marker derived from the file's lines at the time of reading. After the space comes the failure evidence itself. The recording below exercises the same handler with the same commands.

```output trace=compact.json
```

A **traceable summary** identifies the source of the evidence it retains. Follow Figure 11.3 to check one. A short answer can identify the failed case and still leave a route back to the original evidence. A note saying only that a case failed would give a reviewer no file, no line, and no indication of whether the source had since changed.

```figure id=11.3 src=compact
The same path and line number can refer to new text. Compare the version marker before reusing a summary.
```

Keep the session running and open context_log.txt in the chapter directory. Change case-17 on the last line to case-23 and save. Ask for another failure review in that same session and inspect its snapshot.

Compare path, line number, and version marker one at a time. The location can stay fixed while the marker and reported case change. Restore case-17 and save so you can reproduce the recording later.

Each question rereads the fixed path, which is how the program notices new text at the same position. If the file disappears or your permission expires, an old marker cannot retrieve the body. A question about what happened earlier also requires access to the authorized original. The last line answers one narrow question.

Reverse the experiment. Remove log, ask your question, then pin log to make it eligible again and repeat. Predict which turn lacks diagnostic evidence. Check both what the responder says about the case and whether the versioned last line appears in its snapshot.

```text
/context remove log
Review failure
/context pin log
Review failure
/context diff
```

The diff compares material names in the last two assembled requests. If a retained group changes version without changing its name, the name difference can be empty. Use diff to trace removal and readmission.

Use inspect to investigate changes inside a group. If both requests lack the same group, consult the order and budget that governed assembly.

### Ask a question the summary cannot answer

Suppose you also want to know whether another case failed earlier in the same run. Can an accurate copy of the final line establish that? Draw three columns labeled “File on disk,” “Messages submitted,” and “Answer returned.” Fill them separately. Knowledge you acquired by opening the file doesn't automatically belong in the second column.

Choose an early passing record in the sample and change PASS to FAIL. Note its line number so you can undo the edit. Leave the final line alone.

Start a new learning session, enable compaction, request a failure review, and inspect the snapshot. The file now has two failure records. Write how many appear in the snapshot and how you know the other one exists.

“I edited the earlier record myself” is valid evidence for you at the keyboard. The responder can draw only on the submitted messages. Read them from the first block to the current question and look for the earlier case number. Inferring that the entire file contains just one failure would exceed what the retained last line establishes.

Exit and restore the pass you changed. How would you handle a request to list every failure? An authorized reader could scan all lines and select every failing record.

Keep the source and version alongside those results. If even the failures exceed the budget, investigate in segments and tell the next turn which range was already covered. The selection rule needs to follow the question.

### Give a reviewer enough to check the answer

A colleague helping with an investigation may lack permission to open the complete log. Write a short review note containing the task, the selection decision, the shareable failure line, and its version. If two requests contained the same number of messages, how could your colleague identify the right snapshot?

Locate the process and event before following the source reference. An event number can repeat in another session. A single path can acquire new contents.

Two runs can even report the same failed case. Recording these details together lets a reviewer retrace your judgment without receiving the entire conversation.

Try a counterexample. Keep the last line fixed and change only the case number in an earlier passing record. Predict what will change in the three columns.

The line count, retained failure text, and reported case number stay the same. The compact line's version marker changes because it depends on all the source lines. It tells you there was a change somewhere. Locating that edit requires access to both authorized originals.

Restore the passing case number and save. If you've lost track of your edit, compare against the same file in the chapter's starting directory. Inspect the lines you changed before restoring anything, especially if another directory holds an exercise in progress. In the original terminal, submit a fresh request and verify that both the last line and marker are back.

If the marker still differs, inspect individual lines. A trailing space counts even when your editor makes it hard to see. Turn on visible whitespace and compare the edited lines.

The sample splits the text into lines and joins them with newline characters before computing the marker. Matching markers alone do not establish byte-for-byte identity on disk.

## Troubleshooting

**Where did my previous record go?** Events live in the current process. Running lab.py inspect generates its own two requests and numbers them independently of a learning session you just closed. Inspect a question you asked yourself before exiting its session.

**Why did the answer miss a failure I can see?** Start with the snapshot. Finding a line on disk proves it exists there. If assembly omitted log, the responder never received it. If you edited the file, also check the working directory against the sample the running program reads.

**What if the call and receipt sit at the boundary?** Determine whether the task still relies on that action. If so, keep the complete pair. If authorized, a fresh read can supply a fresh result.

When neither fits the task, end the turn and request a narrower question. The exercise recording shows the difference a single character makes.

```output trace=pair.json
```

## Summary

You can now trace an answer back to its request event and point to the specific content block that supplied the failed case number. Reproduce the comparison from an empty session. Keep the long log first, then compact it until the convention appears alongside the failure.

Leave context_log.txt restored and exit. Chapter 12 uses a fresh recording, edualc/probe.json. Take the same question with you. When you change the format, which details must survive?

Cover the right column in Figure 11.4 and check one of the records you changed, working downward from the event number. At the final row, explain how requests containing exactly the same group names could produce different answers.

```figure id=11.4 src=cheat-sheet
Follow the event number to the submitted body, then check material selection and source version separately.
```
