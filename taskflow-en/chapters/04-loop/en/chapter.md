## 4.1 Send the receipt back

At the end of Chapter 3, the TaskFlow search function appeared in your terminal. Who has seen that code? You have.

The Python program that opened the file has a string containing its contents. When the model sent its last reply, the file was still closed. Give it another chance to speak, this time with the contents in front of it.

You'll build a command that inspects the exercise file before answering a question. First you'll use a local script whose choices you can predict. Then you'll plug in the model from Chapter 2.

Work in your own copy of the starter directory. The finished version lives in `ch04/end`. Run these commands from the companion repository root. On Windows, substitute `py -3.12` for the initial `python` if you used that launcher earlier.

```sh
cd ch04/start
python lab.py check-start
```

If Python can't find the lab script, check your working directory before editing anything. Find the directory containing the script and open the nearby recording in `edualc/probe.json`. Look for the first item under `tool_calls` in the response.

Copy its ID onto paper. If you wrote down the function name, find the field named `id` instead. Two requests for the same function can carry different IDs.

```sh
python -m edualc probe --replay
```

Find the matching ID on the local result. Now divide your paper into two parts as in Figure 4.1. In the top part, write the two messages sent with the original request.

Put the system instructions first and the reader's question second. Underneath, put the assistant's complete reply requesting the file, followed by the receipt from disk.

The next request will carry all four messages. Supply the tool declarations separately, just as you did the first time. Cover the receipt and read the original question again.

Where among the remaining messages could you find the temporary phrase from the file? Even a correct guess would leave you unable to point to the line containing it.

```figure id=4.1 src=history
Read downward in time. The second request keeps the original messages and adds the assistant request and local receipt.
```

Here's the route between the two requests. Start with the two original messages in the list. Follow this route when the first reply contains a tool call.

```python
first = reply(messages, TOOLS)
messages.append(first)
messages.extend(dispatch(first["tool_calls"]))
second = reply(messages, TOOLS)
```

The first addition takes one object, the assistant message. The second addition takes a list and adds its members individually. Suppose one reply asks for two reads.

You should gain three messages in all. Appending the list of receipts as one object would leave a nested list where the next request expects a message. Adding the assistant reply once per receipt would duplicate its entire set of calls.

Check the order as well as the length. Put the two receipts immediately after the one message that requested both reads. Draw a line from each receipt back to its own call inside that message.

If either line ends at a tool declaration, look again. A declaration describes a function anyone might request. The ID comes from the particular reply asking you to run it.

Play the model yourself. On the first request, write down a read with the ID `local-1`. On the next request, inspect the role and ID on the last message.

Only a matching receipt lets you go looking for the marker. Listing 4.1 gives those choices to a script with the same calling convention as the live reply function.

```listing id=4.1 file=ch04/end/edualc/loop.py region=scripted
```

Open `edualc/loop.py` in your starter copy and replace the placeholder for the scripted function with Listing 4.1. Keep the run function above it. Save the file and enter `python` in the terminal. When you see three greater-than signs, enter these lines without typing the prompt itself.

```python
from edualc.chat import build_messages
from edualc.tools import TOOLS, dispatch
from edualc.loop import scripted
messages = build_messages("Read the marker in line")
first = scripted(messages, TOOLS)
print(len(messages), first["tool_calls"][0]["id"])
messages.append(first)
receipts = dispatch(first["tool_calls"])
print(len(messages), receipts[0]["tool_call_id"])
messages.extend(receipts)
print([m["role"] for m in messages])
print(scripted(messages, TOOLS)["content"])
```

Track two quantities separately on paper. How many messages does the model see, and how many times has the file been read? After the first call to the script, the history still has two messages.

Returning a request leaves the list alone. Appending that request takes the length to three. Dispatching it opens the file, but the receipt still lives in a separate variable.

Only the call to extend puts the tool role at the end of the history. If the printed list ends with the assistant, look for the missing addition. The final call can now split the receipt into lines and select comments beginning with the marker prefix. It takes the text after the first colon and strips surrounding whitespace.

Consider a marker comment with nothing after the colon. The script finds one matching line yet has no phrase to return. Leaving yesterday's comment alongside today's gives two matching lines.

Choosing the first would conceal the mistake. Both cases warrant the script's answer that it has insufficient evidence.

```python
scripted(messages[:-1], TOOLS)
```

The slice leaves the original four messages intact and supplies just the first three. The assistant has asked for a read and has received nothing back. Inspect the last line of the error for the missing matching receipt.

A script that treated any history ending in an assistant request as a fresh question could open the same file again. Enter `exit()` before editing the module so the next interpreter loads your changes.

## 4.2 Count one turn per request

The four lines on paper assume the model needs exactly two replies. A model that answers immediately would get an unnecessary second request. A model that asks for another read on its second reply would never see the result.

An **agent loop** requests a reply, inspects it, and supplies tool results until the program has a reason to stop. A **turn** starts each time the program asks for one reply. One reply may request several files.

Draw two empty boxes as in Figure 4.2. Cross one out immediately before the first request. If that reply requests a file, open it, preview the result, and add the receipt to the messages.

All that local work fits inside the first box. Cross out the second box before asking again. The last reply can still deliver an answer or request a read. A read can succeed even when no turn remains to interpret it.

```figure id=4.2 src=budget
Follow the remaining turns. The last reply can answer or request a read whose result has no turn left.
```

Compare the starter setup in your loop module with Listing 4.2. Replace the unimplemented ending of the run function with Listing 4.3. The first listing starts at the left margin with the imports.

The second starts four spaces in, at the loop inside the function. Keep your scripted function below them.

```listing id=4.2 file=ch04/end/edualc/loop.py region=setup
```

The dot in the import tells Python to look for tools inside the current package. Running the module command from the chapter directory gives Python that package context. Executing the loop file directly loses it.

The JSON module will turn a function description into a string you can compare. The caller supplies the reply function. The terminal command supplies the script for an offline run and the chat function for a live run.

Decide which variables belong to a whole question. The messages and the record of earlier results must survive from one request to the next. Creating the set inside the loop would forget what happened one request ago.

Creating it outside the function could make a new reader's first read look like a repeat of someone else's. Returning from the function ends the lifetime needed for both records.

The inner function counts reads for this particular question. Its declaration names the enclosing variable so Python can increment that same number. Without the declaration, Python treats the name as local and tries to add one before that local variable has a value.

Pass the function itself when dispatching. Adding parentheses there would increment the count immediately and hand its return value to the dispatcher.

Follow the callback through the starter tools module. The dispatcher passes it to the executor, which passes it to the registered reader. The reader calls it after the file returns text.

A missing file takes the exception path. An unknown file key returns even earlier. Neither reaches the increment. The callback is optional, so the probe from Chapter 3 still works when it supplies only the calls.

```listing id=4.3 file=ch04/end/edualc/loop.py region=bounded
```

Pause at each return in Listing 4.3. The caller receives a reason, a possible answer, and the number of successful reads. Control leaves the function immediately.

The final budget return lines up with the loop. You reach it when the condition becomes false without an earlier return. With a starting budget of zero, even the first call to the model disappears.

Compare the middle value of the return tuple on two paths. If the assistant gave you text, there is something for the caller to display. If the last turn ended with a tool request, the latest text from disk is still a receipt. Returning that text as the answer would make it appear that the model had interpreted a result it never received.

Start Python again and watch what goes into each request. Indent the two lines inside the observer by four spaces. Enter a blank line after them to end the definition before you run the experiment.

```python
from edualc.loop import run, scripted
def observed(messages, tools):
    print([m["role"] for m in messages])
    return scripted(messages, tools)

run("Read the marker in line", observed, limit=1)
run("Read the marker in line", observed, limit=2)
```

In the first run the observer prints just one role list. The loop also prints a receipt. It can read the file once, but it has no chance to ask the script for an answer based on that read. Record all three return values.

In the second run, the history starts fresh. Compare the second printed list with the one you assembled by hand in Section 4.1. Printing inside the observer shows exactly what the script receives before it chooses a response.

Enter `exit()` and return to the TaskFlow ticket. Why does searching for login still return a completed task? Predict which file contains the selection rule before running the command.

```sh
python -m edualc ask "Why are completed tasks listed?"
```

```output trace=search.json
```

Find the search function in the receipt. For each task it converts the title and the query to lowercase. If the title contains the query, it appends the task ID.

Follow a matching task through the same lines twice, once open and once complete. Changing only its status leaves every decision on that path unchanged.

The script in Listing 4.1 checks for that particular title comparison and for the absence of a status lookup. Only then does it report the missing check. You could check status before appending the ID.

The exercise leaves the search function on disk for you to maintain. An equivalent rewrite might fall outside the script's narrow test and yield insufficient evidence. The live model can discuss other code, provided it receives the file you intended.

## 4.3 Decide when to stop

One question that happens to get an answer won't tell you whether the program can stop asking. In Figure 4.3 the stand-in keeps requesting the same file. On the first read it gets A.

Suppose the second read also yields A. Another request has brought back the same evidence. Now suppose the second read yields B. Someone changed the file, and you have something new to deliver.

```figure id=4.3 src=exits
Compare A followed by A with A followed by B. Find the two exits with zero reads.
```

A **stop condition** is a check the program can perform to decide when to exit. Here the program records each group of actions alongside the text they produced. An ID pairs a receipt with a particular call in the current reply.

Two calls with different IDs may still ask for the same work and get the same result. Including the ID in the comparison would let a fresh ID hide every repeat.

Read the construction of the signature in Listing 4.3 from the inside out. The first call goes with the first result, the second with the second result. For each pair, the program takes two items.

It writes the function dictionary as a string with sorted keys, then takes the receipt's content exactly as returned. The outer tuple preserves the order of all the pairs and lets the program store them in a set.

The function dictionary excludes the call ID. Changing one character in the file, however, changes the receipt and therefore the whole signature. The arguments inside the dictionary are already a string.

Sorting the outer keys leaves spaces inside that argument string untouched. Even an insignificant space could make two signatures differ. A fixed budget still puts an upper bound on how often the program asks.

```sh
python lab.py test
```

```output trace=check.json
```

Open the local checker in `check_loop.py`. The test temporarily replaces the file reader with one that returns two chosen values for the same path. You can reproduce a file change between turns without racing the running program to save a change.

The successful read count comes from the reader. A real file whose first line starts with Error still counts as a successful read. Inspecting the English text of the receipt would give a less reliable count.

Why execute the read before comparing signatures? Imagine the last request for the exercise file returned A. If the code compares only the request, it can declare a repeat before it opens the file.

It will never discover the B you just saved. At the other extreme, a comparison that includes a fresh ID could miss a hundred identical results. Match IDs within a reply and compare work and contents across replies.

Counting reads can miss a different mistake. Suppose both reads in a batch succeed, each with its own ID, but the program forwards only the last receipt. The counter correctly shows two while the next request carries only one result.

Find the line that preserves the entire result list. On paper, put one call on each row and write the ID of its receipt beside it. That check also catches two receipts wired to the wrong calls.

Try tracing the two-turn test by hand. After the first read, write its signature in the set and circle the one remaining turn. On the second read, spend that turn before comparing signatures.

If the signature matches, the return inside the loop wins. If the signature changes, the program can keep the receipt and reach the budget return below the loop. Both paths spent two turns and opened the file twice. Only their reasons for ending distinguish them.

Two exits can both show zero reads. If the model supplies text immediately, the program returns the text and marks it unverified. If a call lacks an ID, the dispatcher checks the entire group and rejects it before opening anything.

Try giving both calls the same ID on paper. Which one owns the second receipt? Rejecting the batch before execution prevents even a valid first call from doing work on an ambiguous batch.

```callout kind=pitfall
Confirmation comes after the local read. Declining to send the receipt yields withheld with one successful read. To test rejection before reading, supply an unknown key and check that Path.read_text never runs.
```

## 4.4 Ask a question only this file can answer

Imagine handing the program to someone who saw yesterday's demonstration. They might remember the phrase you used. Ask them to look away while you edit the text after the marker colon in `taskflow/search.py`.

Leave exactly one marker comment, save the file, and keep the new phrase out of your question. Run the offline command in your own practice directory.

```sh
python -m edualc ask "Read the marker in line"
```

```output trace=marker.json
```

The recording shows the file supplied with the book. Which two places should change together in your run? First look for the new phrase in the receipt.

If the old phrase appears there, check where you saved the file and where you launched the command. Next check the answer. A fresh receipt followed by a stale answer points you toward the delivery or extraction step.

You can inspect a recorded live exchange without a key. Open `edualc/ask.json` and compare the request and response in the first item under turns. Search the question for the printed phrase.

The first request carries the instructions, question, and tool declarations. The exercise file first appears at the end of the second request. Match its call ID to the one in the first response before reading the answer.

The first recording says “The marker in the line is: **amber-kite-47**”. Open `ask-alternate.json` alongside it. After the file changed, the recorded reply became “The marker in the line is: **copper-pine-83**”.

Both runs start with the same question. The second request's receipt and the final answer change together. Compare the phrase, the receipt, and the read count. The wording of the answer alone gives you no way to tell where the phrase came from.

Those recordings answer the marker question. The search ticket needs its own evidence. To investigate it live, substitute the question `Why are completed tasks listed?` in the next command.

Find the reported comparison in the copy of the search function returned during that exchange. An answer with zero successful reads remains unverified.

To repeat the marker experiment with your own configuration, set up the gateway in this chapter directory as in Chapter 2. Then run these commands.

```sh
python lab.py check-config
python -m edualc ask --live "Read the marker in line"
```

Inspect the question and tool declarations in the first gateway preview. Enter `yes` if you want to send that request. If the model asks for the file, the program displays the local receipt.

Check that it contains the intended exercise file and enter `y` to release it. The second gateway request has its own preview and asks for `yes` again. You can stop at any confirmation.

If the model answers directly, you won't see the second confirmation. Record the exit reason before deciding whether the exchange demonstrates a read. Now open Python again and give the run function a different reply function. This one always asks for a read with a missing ID.

```python
from edualc.loop import run
def broken(messages, tools):
    return {"tool_calls": [{"function": {"name": "read_line"}}]}

run("Read the marker in line", broken)
```

Predict which step the program cannot reach. The dispatcher needs the IDs for the whole batch before it can execute anything. Read the specific rejection reason and check the third return value.

Compare this run with one in which you declined to send a receipt. There you had a file on screen to inspect. Here the program cannot even establish which receipt to associate with the call. Enter `exit()`.

When you compare the two failure cases, keep the proposed action alongside the observed result. A proposed call with no ID tells you what the assistant wanted, even though the program never ran it. A preview containing file text tells you that the local program obtained the text. To show that the model also received it, locate the matching tool message in the following request.

Close the book and rebuild the exercise in a fresh copy of the starter directory. Write the two branches of the scripted function first, then the run function. Save a separate copy of your Chapter 3 dispatcher and rewrite it from a blank file in your practice copy.

Keep the chat interface, exercise file, and external checker. Once both modules work, remove the line that adds receipts and observe where the script stops.

Restore the pieces in stages. Have the stand-in ask for one read and check the function name, arguments, and ID. Connect the dispatcher and try a registered key followed by an unknown key.

Only then let the stand-in answer again. Changing the last ID on paper isolates a pairing error more directly than rereading the disk.

Keep the earlier receipt format when rebuilding the tool. Give the reader, executor, and dispatcher an optional callback, initially absent. The dispatcher passes it to each execution.

The executor passes it to the registered function. Only the reader calls it, after it has obtained the text. Draw one box for each layer and mark where the count increases. If you marked two boxes, even one successful read could count twice.

Supply two valid calls with different IDs. Predict the number of receipts and successful reads. Next change only the second call's arguments to an invalid value.

Both runs produce two identified receipts, but only the first read succeeds in the second run. Finally give the second call an empty ID. Validation now rejects the entire batch before the first file opens. Changing one field per run separates ID validation from argument checking and disk access.

Restore the two stopping branches. Hold the contents steady to test repetition. Then keep the request steady and change the contents. Restore the line that extends the messages with all results and run the checker in the practice copy where you wrote the code.

```sh
python lab.py test
```

This checks your own run function and dispatcher. After the two exercises, compare your work with the programs in the repository's solutions directory. Those programs load the finished chapter, so they can pass even if the loop in your own copy is incomplete.

Cover the third column in Figure 4.4. For each row, explain what stopped the program and what evidence you have that a read occurred. In the next chapter you'll leave a record of each step so you can find the stopping point after a pause.

```figure id=4.4 src=cheat-sheet
Check the budget, the messages kept, and the reason for stopping against the evidence from disk.
```
