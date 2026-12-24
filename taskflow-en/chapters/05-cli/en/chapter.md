## 5.1 Which call opened the file?

Your assistant says it read the search function. Its reply asked for two reads, and one of the requests misspelled a file key. Which call opened a file?

Leave the final answer covered for now. Open two terminals in the companion code. Use ch05/start in the first terminal and ch05/end in the second. Keep each terminal in its own directory so your experiments use the intended copy of TaskFlow.

Run the starting check from the directory containing lab.py in the first terminal.

```sh
python lab.py check-start
```

Chapter 4 gave run a function that printed a receipt as soon as it became available. Imagine wanting to look up the third entry ten minutes later. The function needs somewhere to keep what it prints.

An **event** is a record of something observable that happened during a session. Give the session an empty list. Each time something happens, append a row with the current length plus one as its number.

Continue using the same list after the first question ends. Suppose you ask a second question and later look up event three. Its number should still take you to the same action on the first question. The question number occupies a different column, so you can also find all the events that belong together.

Open ch05/start/edualc/session.py and find the placeholder inside the event method. Replace its NotImplementedError with the body of event in Listing 5.1. Keep the indentation.

Save the file and run python lab.py test in ch05/start. Check the read counter against the other method in the listing. Recording a row and counting a file read have separate jobs.

```listing id=5.1 file=ch05/end/edualc/session.py region=record
```

Draw six columns on paper. Head them Number, Question, Round, Kind, Call ID, and Detail. For the first request, write request under Kind and copy the ID supplied by the model.

Cover the rest of the page. From this row alone, you know the model proposed something. To find out whether it worked, follow read_line from Chapter 4 to the callback after read_text succeeds.

An invalid argument can still reach the end of execute. In that case the successful-read callback never runs. Compare the counter immediately before and after execution. If the values match, write no read under Detail.

```figure id=5.1 src=events
Find read-1-1 in the next recording. Follow it from request through execute to return. Which event confirms the read?
```

In Figure 5.1, return means the program prepared a receipt for the model. That receipt carries the original call ID. Look for a later model event to see whether the conversation reached another model round.

The stop row marks the end of the question. The requests counter counts attempts to call the model. In the offline exercise, the program calls a local stand-in, with no network charge.

Switch to the finished version in the second terminal. Start the learning terminal and enter each line below, pressing Return after each one. The word invalid tells the local script to use an unregistered file key in the second call.

```sh
python -m edualc --learn
```

```text
invalid
/status
/exit
```

```output trace=invalid.json
```

Find both call IDs. For each one, follow the request, execute, and return rows. Cover the second receipt with a finger and count the reads again.

One read still succeeded and the second execution still produced an error. Even if someone accidentally removed that receipt, the read count would look correct. Matching receipts by ID tells you which result went missing. Conversely, counting two receipts tells you little about disk access.

Try locating a row from a colleague's description. “First question, first round” leaves several possible rows. “Second call” narrows the search to three.

Add “execution” and you can point to exactly one. This is why the detail command accepts an event number. When a colleague instead asks what happened to a particular call, use its ID to move between rows.

Follow the failed call backward from its receipt. Find the execution with the same ID and check its detail. Then open tools.py and follow argument parsing into the handler.

Even when the argument has the expected name, its value must identify a registered file. The missing key fails that check before the handler can look up a path. Editing the path on disk would leave this failure exactly where it was.

What if the model proposed two calls and the event list contains only one request? The program handles calls one at a time. While it pauses between them, the model's list describes both calls and the event list describes progress so far. Write down when you looked. “Immediately after the first receipt, the second call had yet to execute” gives you a prediction you can test by advancing the session.

Read the last three rows of the recording from left to right. Row seven belongs to the second tool call. Row eight has a dash in the ID column because a model round can deal with several calls. Row nine has the same round number as row eight. The program recorded two events in that round, even though the round produced only a text answer.

Use those rows to check a colleague's report that “request two failed.” The second tool call returned an error, yet the second request to the model produced a final answer. Ask the colleague for the call ID or the model round. You would investigate different code depending on which of the two they meant.

## 5.2 Ask another question in the same terminal

Remember input from Chapter 2? It waits for one line and returns it. The program then runs the next statement.

Put that wait inside a loop and you can return to the same prompt as often as you like. Start Python in ch05/end. Enter the loop below, then a blank line to run it. At learn>, try a blank line, a question, and /exit. Leave Python with exit().

```python
while True:
    line = input("learn> ").strip()
    if line == "/exit":
        break
    if not line:
        continue
    print(line)
```

Replace the print with a choice. Split at the first space to get a possible command and its argument. For example, a detail query gives you /inspect followed by 3.

A leading slash sends the line to a local command handler. For an ordinary question, pass on the whole line. Otherwise a question such as “Read the marker” would reach the model as a single word.

Keep misspelled slash commands on the local path too. A user trying to inspect an event should be able to correct a typo without spending a model request. The diagram follows one question from the prompt and back again.

```figure id=5.2 src=loops
Follow a question into the inner loop. When it finishes, return to the outer loop to wait for input.
```

Compare your sketch with the outer loop in Listing 5.2. When the input stream ends, input raises EOFError. Catching it lets the terminal finish cleanly when you replay commands from a file.

```listing id=5.2 file=ch05/end/edualc/inspector.py region=terminal
```

Trace Figure 5.2 on paper. The first model round returns two calls. The program prepares both receipts locally. The second model round returns text and finishes the inner loop.

The outer loop now waits for input again. If you enter /trace, the handler looks up the list. Enter /exit and the outer loop reaches its break. Write the two stopping conditions on separate lines so you can tell which loop a command affects.

Create the Session once, before the outer loop. Imagine creating it immediately after reading a line instead. The question would run and print its answer. At the very next prompt, /trace would start with an empty list. The owner of the message history must also survive across prompts if you want the next question to inherit completed answers.

Start the finished program again with python -m edualc --learn. Ask two ordinary questions and enter /status after each answer. Compare the history lengths.

A batch of tool calls occupies one assistant message. Each receipt occupies a separate tool message. The offline script follows a fixed sequence, so a growing history alone tells you nothing about how well it understands a follow-up question.

Try /help, /trace, and /inspect 3. Ask for /inspect 999 and look at the range the terminal offers. Put several of these queries between two status checks.

The requests value should stay the same. Looking up the third event needs only its summary. The call ID and execution detail let you check the relevant action without printing a full request or revealing the contents of the file.

If the screen says there are no events, check which prompt you are using. Exiting and starting the program again starts a new list. In a fresh session, enter a blank line and query the status.

The read and request counts should still be zero. Ask a question, wait for the answer, and inspect event three again. Label your worksheets by session so a number copied from yesterday cannot send you looking in the wrong list.

Try a typo on purpose. Enter /stauts and predict whether the program will read a file. Use /status to check.

Now enter stauts without the slash and check again. The second input follows the ordinary question path. If a colleague reports that a status check caused two file reads, ask for the exact input, including its first character. These two spellings exercise different parts of the program.

You can try a query of your own without editing the terminal. Enter /exit, then start Python in the finished directory and enter the following lines. Predict whether asking for a count will add anything to history.

```python
from edualc.inspector import Session
session = Session()
def count_events(session, argument):
    return str(len(session.events))

commands = {"/count": count_events}
print(session.handle("/count", commands))
print(session.handle("/status"))
```

The dictionary stores the function itself, so its name has no parentheses. Adding parentheses would call it while building the dictionary, before either argument was available. When the command runs, the dispatcher supplies the current session and the remaining text. Keep that second parameter even though this particular query ignores it. Testing the query here lets you distinguish an incorrect command registration from a change in the session it inspects.

## 5.3 Stop before the second read

If you wait until the terminal reports the second successful read, you can only stop a later action. How can the program return control to you before opening the file? Python lets a function pause at yield.

Calling a function that contains yield gives you a generator. Its body starts running when you call next and pauses when it reaches a yield. Try these two stopping places in your Python window.

```python
def two_steps():
    yield "request"
    print("opening the file")
    yield "execute"

pending = two_steps()
first = next(pending)
```

When the assignment to first finishes, you have the word request. The message about opening the file has yet to appear. Advance again to see it.

Alternatively, start another generator, advance once, and close it there. That copy will never reach the print. Replace the print in your sketch with a disk read and you can see why the placement of a pause matters.

**Single stepping** means advancing the question to one pause at a time. In session.py, follow walk and locate the execute call between two yields. Check where /next enters the program. Both ordinary execution and single stepping use the same tool handler. Later, when you put a permission check at that entrance, a person advancing by hand will reach it too.

```figure id=5.3 src=pending
Pause after the second request and before its execution. The first read has already happened.
```

Each yield in Listing 5.3 can give you the terminal back. Circle the assignment that commits the message history. Underline the call that performs the file operation. Those two marks are in different parts of the function.

```listing id=5.3 file=ch05/end/edualc/session.py region=walk
```

Leave Python with exit(). Start a fresh offline terminal, enter /step, and ask Read twice. The question is now queued. Follow Figure 5.3 by entering /next five times.

Before pressing Return each time, predict the next row. The first step obtains the model response. The second shows the first proposed call. Only the third opens the file.

The fourth step prepares the receipt. The fifth shows a new call ID. The program has yet to execute that second call. Enter /stop, /status, and /inspect 3. Use the recorded session below to compare the order of your rows.

```output trace=stop.json
```

Ask another question immediately. Step mode stays on. Keep advancing until the stop detail says answer. This question's first model call starts without the previous question's unfinished messages.

To see why, look at the beginning of walk. It copies completed history into a temporary list and appends the user question there. This code only appends messages. A shallow copy suffices because it never changes fields inside an existing message.

Why avoid deleting the last entry from saved history on cancellation? The temporary list might already contain an assistant message and a receipt. Removing the receipt alone would leave a call without a matching reply.

Committing only when the final answer arrives avoids guessing how many entries to remove. Missing IDs, repeated IDs, and failed requests can all leave the temporary conversation behind. Events and counts still account for work that took place.

Try a cancellation after one whole question has already finished. Write down the history length. Advance the second question five times and stop.

History should have the value you copied, while reads should have gone up by one. A history of zero would mean the completed exchange disappeared too. The companion test goes further and compares the saved messages individually. A replacement message could otherwise hide behind an unchanged length.

Move the stopping point earlier. Start a fresh terminal in step mode and queue a question. As soon as the pause prompt appears, enter /stop and inspect the trace. The cancellation gets its own event number even though there was no model round.

Queue another question and check its number. Question numbers count work you scheduled. For local model attempts, consult requests. For actual live usage, consult the gateway's usage record.

Repeat with three advances. Stop just after the first execution and before the first return. Has the program queued a receipt for the next round?

The read counter has gone up, but the generator paused while reporting the execution. It must resume once more before it appends the tool message. Try again with four advances. Compare both traces to identify the two different moments when the file was read and its contents entered a pending message.

Suppose the assistant gives two calls the same call ID. Should the first one get a chance to open a file? In a fresh Python window, replace the reply function on one session instance. This version returns two calls with identical IDs. Predict the read count before running it.

```python
from edualc.inspector import Session
session = Session()
def duplicate(messages, number):
    return {"role": "assistant", "tool_calls": [{"id": "x"}, {"id": "x"}]}

session.ask = duplicate
print(session.handle("Inspect"))
print(session.handle("/status"))
```

Find the line in Listing 5.3 that collects IDs. A set collapses identical strings into a single entry, making it shorter than the original list. The program rejects the whole batch before it reaches the loop over individual calls. It already called the stand-in to obtain that batch, so requests and reads differ. Remove the instance attribute to restore the original method.

```python
del session.ask
print(session.handle("Inspect again"))
```

Which question owns the first model event after recovery? The failed attempt remains visible in the event list. Only the recovered question contributes to completed history.

Leaving invalid calls there could send those duplicate IDs along with a perfectly good new question. Recovering in the same process tests this boundary. Restarting Python would clear both the messages you wanted to discard and the evidence you wanted to keep.

## 5.4 Where will the next request go?

Enter exit() to return to the shell. In the finished directory, start python -m edualc --learn again and enter /model at the learning prompt. A **model profile** names the source of replies, the model, and the tool for the session.

Copy the current name and the source shown beside it. The script profile constructs actions locally. The replay profile reads previously saved responses in order.

The model name in a recording tells you who answered at recording time. Reading that name on screen does not establish that the terminal has contacted the provider today. Try /model alt and check the selection afterward. An unconfigured name should be refused. Now enter /model replay, ask Read the marker, and look at the name attached to the next model event.

```output trace=switch.json
```

The replayed answer describes the exercise file as it was when the exchange was recorded. Imagine changing the marker in your local copy this morning. An old reply containing the previous marker would tell you little about today's file. Use an offline switch to observe where the next response comes from and whether the old history survives. Comparing two recorded answers would require knowing what each model received at recording time.

Try a change while a question is pending in step mode. The session keeps its current selection. A change halfway through could give a second source a conversation containing a tool call requested by the first one. Its receipt might even be waiting to go out. Finish or cancel the pending question before asking a different source to take the next one.

Follow Listing 5.4 with the names from your terminal. First identify which names the current mode permits. Then find the check for an active question. Only an allowed selection made at a suitable time can reach the code that clears history.

```listing id=5.4 file=ch05/end/edualc/inspector.py region=select
```

For an optional live run, set up .env in ch05/end as in Chapter 2. Edualc looks in the current directory, so it will not find the file in ch02.

Run the command below from ch05/end. Enter /model deepseek and ask a question about the local exercise file. The gateway shows the destination model and the data before sending a request. It waits for your confirmation. To inspect the configuration alone, use /model and exit.

```sh
python -m edualc --learn --live
```

One verified live model is enough for this exercise. Use the two offline sources to practice changing profiles if you have no second verified model. Two names that point to the same model still give you one model. Check the displayed model field when someone gives you two profile names to compare.

In the recorded live session, the model was deepseek-flash and the question was Read the marker in line. At the first confirmation, the outgoing data included the question and tool description. At the second, the pending data included amber-kite-47 from the end of the file.

This was the first opportunity for that content to leave the machine. You can decline at that prompt. In the recorded run the request went through, and the answer contained the same marker.

```text
answer | reads=1 requests=2 history=5
```

How did one question produce five messages? Start with the system instruction and add the user's question. The assistant proposed a tool call, the machine supplied the receipt, and the assistant gave its final answer.

Change one condition on paper. If you declined at the second confirmation, how many reads would already have succeeded? The file had already been read before the gateway displayed its contents for review.

Go back to an offline session and finish one question. Record its history length. Select the same profile again and check the length. Then choose the other valid profile and check once more.

Read the last lines of Listing 5.4. The old and new names must differ before history is cleared. Repeating a selection can confirm which profile you are using. Changing sources starts the next question with a fresh system instruction.

Earlier events remain available after the change. Hand the terminal to a partner with only the most recent answer visible. Ask them to identify the response source, count the successful reads for that question, and determine whether it inherited any history.

For the first two, match the model and execution details to the question number. The third requires care. Status shows the current total and the event summaries omit earlier message bodies.

If nobody wrote down the previous history length, several starting conditions may fit the final number. Record which observation you need before repeating the experiment. This time have one person operate the terminal while the other records status on both sides of the switch. Include the question number and the commands typed between observations. A before-and-after pair lets you attribute a change to a particular command.

Exchange roles and try switching during an active question. Check both the refusal and what happens on the next advance. If the original call ID still appears where expected, the pending operation survived. If completed history disappeared on refusal, earlier exchanges would be lost even though the selected profile stayed the same. Both observations belong in a test that claims to preserve a busy session.

Keep Figure 5.4 beside your prompt. To investigate a past read, check status and then follow its call ID through the trace to the execution detail. To prevent a future read, take control before execution. In the next chapter you will have to distinguish files with the same name. You can already ask which action supplied the evidence for an answer.

```figure id=5.4 src=cheat-sheet
Find the command for the action you want. Before advancing, decide which operation you are ready to allow.
```
