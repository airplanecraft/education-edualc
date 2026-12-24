## 3.1 Read a file by a fixed name

Find the search bug before you ask the assistant to explain it. In Chapter 1, searching for login returned both the completed T1 (Login timeout) and the unfinished T2 (Login button). Only T2 belonged in the results.

In Chapter 2 the assistant talked about tags, although it had never seen the implementation. This time you can check every line of the evidence against the file in your editor.

Open `ch03/start` in the companion code. You can do the file-reading exercises offline. Set up the gateway as in Chapter 2 only if you choose a live run.

Run both commands below. The directory printed by the second should end in `ch03/start`. Python resolves a relative filename from the directory where you run it.

Two copies of the same project can therefore produce different evidence from exactly the same command.

```bash
python lab.py check-start
python -c "from pathlib import Path; print(Path.cwd())"
```

If you're starting here, the starter includes the Chapter 2 chat program. To bring your own work along, open both chapters' starter copies of `edualc/chat.py` side by side. Transfer just make_payload, read_reply, and reply from Chapter 2 into the corresponding places in Chapter 3.

Keep the imports, the other functions, and the startup code at the bottom. Run `python lab.py check-start` again. This check supplies reply with a local response and checks whether it can extract the text.

Try breaking that connection deliberately. Rename `def read_reply` to `def read_reply_old`, leaving the call inside reply alone. Save and rerun the check.

Which name does the error tell you Python still needs? Restore it and run the check until you see Ready.

Open `taskflow/search.py` and find `matches.append(task["id"])`. Read the condition immediately above it. Both titles contain Login, and the condition checks only the title.

That explains why both IDs reach the list. You want the assistant to see the text that contains this condition. Reading the source is enough.

Start the Python interpreter and enter these lines one at a time.

```python
from pathlib import Path
source = Path("taskflow/search.py").read_text(encoding="utf-8")
print(source, end="")
```

Path represents a filename. The next operation, read_text, opens that file and decodes its contents as UTF-8. With `end=""`, print leaves the final newline up to the file.

Try `print(repr(source))` and locate the character after the last line. When Python displays the same text inside a dictionary, it can show a backslash and an n in place of a visible line break. The characters stored in source haven't changed.

Change only the filename to `taskflow/missing.py` and try the read again. Follow the exception to FileNotFoundError. What happens if you print source now?

The failed assignment can leave its previous value intact. Printing a perfectly good search function could make the failed read look successful. Put the read and the successful return inside one function so that the caller gets a separate result for a failure.

Leave the interpreter and open `edualc/tools.py`. Keep its Path and json imports and add Listing 3.1 below them.

```listing id=3.1 file=ch03/end/edualc/tools.py region=read
```

After editing a module, leave the old interpreter with `exit()` and start `python` again from the chapter root, the start directory that contains lab.py. Otherwise an imported function can still contain the previous version of your code. Ask the new function to read the file once.

```python
from edualc.tools import read_line
print(read_line("line"), end="")
```

Try `read_line("taskflow/search.py")`. You gave it the exact name of a file on disk. Why does it reject the request?

The caller chooses a registered key. Your local program chooses the path that key is allowed to open. If you move the file later, you can change the registration in one place without changing what callers ask for.

```figure id=3.1 src=read
Follow line to the fixed path. From the read operation, trace what comes back on success and when the file is missing.
```

Locate the fixed path in Figure 3.1 and temporarily replace it in your function with the missing filename you just tried. Restart Python, import read_line again, and give it the valid key line. Compare this error with the one you got from passing a path as the key.

One occurs before Python touches the disk. The other reports what happened when Python tried to open the file. Restore the filename.

You have tested both branches without deleting any exercise files.

An empty file gives you a third outcome. The read succeeds and produces zero characters. If the missing-file branch also returned an empty string, the code that called read_line would have no way to tell those outcomes apart.

## 3.2 Tell the model which tool it can request

Your Python function exists locally. The messages you sent in Chapter 2 said nothing about it, and the model can't inspect your desk. Add TOOLS from Listing 3.2 after the imports in tools.py and before the function definitions.

Compare the name read_line in the listing with the name after def in your local code. The first tells the model what to request. You'll connect that name to the Python function in the next section.

Copy the entire listing to the top level of the module.

```listing id=3.2 file=ch03/end/edualc/tools.py region=declaration
```

A **tool declaration** tells the model which action it may request and what information to supply. Read this one from the inside out. The permitted value is the string line.

It goes in a field named key. That field is required, and additional fields aren't accepted. The outer list leaves room to offer several tools in a single request.

Look through the dictionary for `matches.append(task["id"])`. Sending this description tells the model how to ask for evidence. The line of source code is still on your machine.

Open your copy of edualc/chat.py. Keep the imports and build_messages. Replace the entire make_payload function with Listing 3.3 and save.

```listing id=3.3 file=ch03/end/edualc/chat.py region=payload
```

Leave the old interpreter and start Python again in the chapter root. Use a dummy model name to compare the two request bodies without contacting a provider. Predict the results of both print statements before running them.

An empty list preserves the old chat request. A nonempty list offers the model a tool to consider when it responds.

```python
from edualc.chat import build_messages, make_payload
from edualc.tools import TOOLS
messages = build_messages("Read line to explain the search bug")
plain = make_payload("offline", messages, [])
offered = make_payload("offline", messages, TOOLS)
print("tools" in plain, "tools" in offered)
print(plain["messages"] == offered["messages"])
```

Previously read_reply extracted the assistant message and passed only its content to the interface. Suppose the assistant requests a file and writes no explanation in that response. Returning only the text would discard the one part of the message you need to act on.

Use these two hand-built examples to try the branches. They're practice inputs you can change freely. You'll compare them with a recorded exchange later.

```python
text = {"role": "assistant", "content": "Which tasks do you mean?"}
request = {
    "id": "practice-A", "type": "function",
    "function": {"name": "read_line", "arguments": '{"key":"line"}'},
}
action = {"role": "assistant", "content": None, "tool_calls": [request]}
```

Follow both messages through Figure 3.2. For text, `text.get("tool_calls", [])` returns the empty list you supplied as the default. Try the same operation on action.

It gives you one request. Inspect the type of `action["tool_calls"][0]["function"]["arguments"]`. The braces on screen are part of a string.

The local execute function will use json.loads to convert that string into a Python dictionary. Chapter 12 returns to the conversion between these representations.

```figure id=3.2 src=message
Check for requests first, then inspect the text. A request with no text still needs validation. An assistant message with neither cannot proceed.
```

Replace the old read_reply with Listing 3.4. Add text_only immediately below it as shown, then save the module.

```listing id=3.4 file=ch03/end/edualc/chat.py region=parse
```

After checking for errors and empty choices, read_reply accepts a tool request or a reply with at least one non-whitespace character. Restart Python, reenter the definitions of text, request, and action above, then wrap each example in the same outer structure a response uses.

```python
from edualc.chat import read_reply
for example in [text, action]:
    response = {"choices": [{"message": example}]}
    assert read_reply(response) == example
```

Press Return once more after the last indented line to submit the loop. If both comparisons pass, both messages made it through the check intact. Enter `exit()` to return to your terminal.

The old chat program still needs to put the actual first answer into the history it sends on the second exchange. If you put the whole message dictionary in content, a field that used to contain a string will contain another object instead. Replace reply with Listing 3.5 so it passes the tool list all the way through to the request body.

```listing id=3.5 file=ch03/end/edualc/chat.py region=reply
```

Replace everything from dialogue to the end of the file with Listing 3.6. Trace each print back to text_only. The new startup code supplies an empty tool list on both exchanges.

```listing id=3.6 file=ch03/end/edualc/chat.py region=dialogue
```

Run `python -m edualc.chat --replay`. Enter the same two questions as in Chapter 2 and inspect the history in the second request. Match the wording of the recording exactly.

## 3.3 Validate a request and return a result with its ID

Give the request inside action to a local function. Enter `python` in the terminal and try the following lines. Notice the missing parentheses after the second read_line in the dictionary.

Python stores the function itself. Looking it up by name retrieves it. Which line opens the file?

Trace the value of handler until you find the parentheses that call it.

```python
from edualc.tools import read_line
registry = {"read_line": read_line}
handler = registry["read_line"]
print(handler("line"), end="")
```

The model supplies a name as a string. It can select only a function you've registered. Then consider the arguments. The declaration describes their expected shape, but the text you receive could be damaged, omit a field, or include something extra. **Argument validation** checks the actual values in this request before you run the function.

Start at the top of execute in Listing 3.7 and find the call to handler. Imagine three edits to a request. First substitute an unknown name.

Next keep the name and set arguments to a lone opening brace. Finally give it the string `'{}'`. Locate the early return for each case.

With an unknown name there's nothing to look up, so there's no reason even to decode the arguments. The lone brace fails during decoding. The empty object decodes successfully, but the resulting dictionary doesn't contain the required field.

```listing id=3.7 file=ch03/end/edualc/tools.py region=execute
```

Enter `exit()`, append execute to tools.py, and check that `import json` is still at the top. Save, restart Python, and reenter the request dictionary from Section 3.2. Compare one valid request with a copy containing an extra field.

```python
from edualc.tools import execute
print(execute(request))
extra = dict(request["function"], arguments='{"key":"line","limit":20}')
print(execute(dict(request, function=extra)))
```

The first call should print the source. The second should report that only one argument named key is accepted. Check the original request: the extra field belongs to the copy.

At the end of execute, the function that owns the file still checks the fixed key itself. An unfamiliar key can pass decoding and field-name checks and still never reach read_text. Ignoring an unexpected limit would leave the caller believing you'd shortened the file as requested.

Returning an error tells the caller what happened.

Two requests in a batch can have the same name and even the same arguments. They're still separate requests. A **call ID** comes from the model response.

Your program copies the request's id into the result's tool_call_id, preserving its value. The result also carries the role tool and the content the function returned. A missing file gets an error result with the same ID.

Otherwise the assistant on the next exchange would have to guess which request failed.

Try matching two practice results with different contents. B arrives first. The dictionary by_id indexes results by their IDs, while the loop at the end visits them in *request* order.

Before running it, cover the second result. What would happen if you assigned the first result you saw to the first request?

```python
results = [
    {"tool_call_id": "B", "content": "rules text"},
    {"tool_call_id": "A", "content": "line source"},
]
by_id = {row["tool_call_id"]: row for row in results}
for wanted in ["A", "B"]:
    print(wanted, by_id[wanted]["content"])
```

Submit the loop with an extra Return. Check that A gets source and B gets rules, then leave with `exit()`. Listing 3.8 checks IDs before it reads any file.

A set keeps distinct values only. For example, `len(set(["A", "A"]))` is 1 even though you started with 2 requests.

```listing id=3.8 file=ch03/end/edualc/tools.py region=dispatch
```

If two results both carried A, inserting the second into by_id would overwrite the first. A missing ID wouldn't give you a usable lookup key at all. The companion dispatch function makes two passes.

On the first pass it stores each ID in seen and stops the entire batch on an empty or duplicate ID. Once all IDs pass, the second pass calls execute for each request. Add dispatch to tools.py, save, restart the interpreter, and reenter text, request, and action from Section 3.2.

Try this offline exercise.

```python
from edualc.tools import dispatch
print(dispatch([request]))
broken = dict(request, id="")
dispatch([request, broken])
```

The last line should raise an error before dispatch reads even the first file. With an unmatchable batch you cannot reliably report results for its members. With valid IDs and a bad argument in one request you can still report exactly which request failed.

Enter `exit()` and run `python lab.py test`. The checks temporarily replace read_text with a stand-in that counts calls, then supply an unknown name, malformed arguments, and duplicate IDs. Moving a read ahead of field validation could still produce exactly the same visible error. The count would reveal that the program had already opened a file.

Count the reads yourself. Start Python again and enter the lines below. Press Return again after the indented block.

Inside the with block, patch substitutes for the disk operation. When Python leaves the block it restores the original function. Predict the count before running it.

What would make the count go from zero to one?

```python
from unittest.mock import patch
from edualc.tools import execute
fn = {"name": "read_line", "arguments": "{}"}
with patch("pathlib.Path.read_text", return_value="sample") as read:
    print(execute({"function": fn}))
    print(read.call_count)
```

Change `"{}"` in fn to `'{"key":"line"}'` and rerun the entire with block. Use `exit()` when you're done.

### Stop after the first tool result

Open the supplied `edualc/__main__.py`. Python enters this file when you run `-m edualc`. Follow the two routes into probe.

The live route builds messages from the question and calls reply with TOOLS. The recorded route extracts an assistant message of the same shape from response in probe.json. They share the rest of the path.

The program displays the message, looks for tool_calls, calls dispatch, and prints each result. Keep this startup code and inspect the last line after dispatch. The program ends there, without sending a second model request.

```bash
python lab.py demo
python -m edualc probe --replay
```

The record below comes from processing a real response offline. Its assistant content is an empty string. Compare id in the request with tool_call_id in the tool message. Check the whole string, including its last character.

```output trace=probe.json
```

The first command displays the saved exchange. Locate tools in the request body and the ID in the response. The second command takes the recorded assistant message and executes its request in your current directory.

Today's file determines today's result. Add an English comment on a new line at the end of the exercise copy of search.py, then run the recorded probe again. The model's original arguments and ID stay the same.

Can you find your comment in the local result? Remove it to restore the chapter source.

For a live run, configure your environment as in Section 2.3 and inspect the request body shown by the gateway. Once you confirm the model call, the program displays the request or answer it receives. The recorded route is sufficient for the reading exercise.

```bash
python -m edualc probe --live "Read line to explain the search bug"
```

If the model sends only text, the interface reports that it read no file. Even a correct guess about the missing status check is evidence only of the answer it gave. If you see a tool request, write down its ID and find it again on the tool result.

Compare the returned source with search.py in your editor, from the opening description through the function definition and return statement to the line endings. You now have evidence of a local read. For the model to cite what you read, your program must send the result back.

Chapter 4 picks up there.

```callout kind=pitfall
The word search in an answer cannot establish that a read took place. Find the ID in the assistant’s tool_calls, then find the actual source line in the matching tool result.
```

### One batch, two different outcomes

Imagine collecting two items at a desk. One slip leaves the compartment blank. The other gives a perfectly clear location.

Would you return both slips or collect the second item and attach a missing-information note to the first? Use the code to find out how much discretion this program has.

Start Python in ch03/end. Build two requests with the same small helper. These are hand-built inputs and require no key. Leave a blank line after the function so the interpreter knows you've finished its definition.

```python
from edualc.tools import dispatch
def make(key, raw):
    return {"id": key, "type": "function",
            "function": {"name": "read_line", "arguments": raw}}

a = make("desk-a", "{}")
b = make("desk-b", '{"key":"line"}')
```

Write down the two IDs and leave a space beside each for the first line you expect back. The first request contains a pair of braces but says nothing about which item to fetch. Run the following loop, submitting it with another Return after the indented line.

```python
for row in dispatch([a, b]):
    print(row["tool_call_id"], row["content"].splitlines()[0])

```

These are the two lines from the local run. The three quotation marks on the second line open the description in the source file.

```text
desk-a Error: expected exactly one argument named key.
desk-b """Return matching task IDs.
```

Read the print expression from the inside out. The current result is row. Its content contains the returned text.

Calling splitlines() separates the text at its line endings. Selecting the first element lets a whole source file and a short error fit into the same narrow display. The tool still read the entire file.

Only the final print expression limited what you saw.

Switch the order of the requests and run the loop again. How do you identify the slip with the missing information now? If your note says “the first line has the error,” you'll have to rewrite it.

If it says desk-a, find that ID in either position. Next give a the same valid arguments as b. The first lines now match too.

You cannot recover the ID by guessing from the content.

Try giving both requests the same ID and valid arguments. Before executing the next lines, trace dispatch to the first statement that could open a file. How many IDs will it have examined before it gets there?

```python
other = make("desk-b", '{"key":"line"}')
dispatch([b, other])
```

The interpreter stops at a statement raising ValueError. Read the last line of the error and then locate the check against seen. The first slip put its ID in the set.

The second found its own ID already there. The program was still inspecting slips, so the code that collects files never ran. An empty argument object and a duplicate ID might both look like badly filled forms, but their effects extend to different parts of the batch.

Use this case to review your own implementation. If you merged the two passes and fetched each item immediately after checking its slip, what would already have happened by the time you noticed the duplicate? A read of an exercise file might leave no visible sign in the terminal.

Imagine a tool that sent a page to a printer. Raising an exception later wouldn't take the paper back.

You could design a different contract that abandoned every request after a single argument error. Look back at the first pair of results before adopting it. The caller needs to know whether the second read succeeded, failed, or was never attempted.

Those three reports lead to different decisions about the next exchange. Leave the interpreter with exit().

### Three ways to get no text

Label three scraps of paper “the assistant didn't answer,” “the tool failed to read,” and “the tool read an empty file.” Put them beside the requests you just traced. For the first, check whether the assistant asked for a file. For the second, find the tool's error.

For the third, inspect the size of the file you asked it to read. Each leaves you without useful prose, but the evidence you need lives in a different place.

Test the last case in a temporary copy. Save the original text, then empty the copy of search.py while keeping its filename. Restart Python in this copy of ch03/end, import read_line, and print repr(read_line("line")).

Two adjacent quotes represent a successful read of an empty string. What happens if you try to take the first element of splitlines() as you did before? An empty list has no first element.

Check whether there are lines before choosing between displaying the first one and reporting an empty file. Restore the text, enter exit() to return to the terminal, and switch back to ch03/start.

## 3.4 Review and quick reference

Use Figure 3.3 to check who can open the file. Then follow an ID from a request into its result. When something goes wrong, find the corresponding step before changing your code.

```figure id=3.3 src=cheat-sheet
One file read. Check the declaration, arguments, and batch IDs before running the local function.
```

For the extension exercises, make a separate copy of a directory that passes the tests. Exclude .env and local records. When you reverse two results, use files with different contents. If you read the same file twice, a program that assigns the wrong IDs might still display perfectly plausible text.

Close the finished version and run the old chat recording, the single-request tool recording, and the local checks from the chapter root. Carry three pieces forward: reply can return a complete assistant message, TOOLS describes the available action, and dispatch checks IDs before doing any work. The Chapter 4 starter adds a marker to taskflow/search.py for you to find.

Start Chapter 4 in a fresh copy of ch04/start. Keep its marker and callbacks intact. Only the optional live exercise needs credentials.
