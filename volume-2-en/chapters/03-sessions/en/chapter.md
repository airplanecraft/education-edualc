## 3.1 Record what happens on either side of a tool call

Your terminal closes just after you approve changing a ticket from waiting to ready. You open the file again. It says ready.

You also remember promising someone a test result. If you approve the write again, will you finish the interrupted job or do part of it twice? On three slips of paper, write “change requested,” “card changed” and “test passed.” Which slips could you give your colleague with the evidence you have?

Open a system terminal in ch03/start in your extracted companion. Use the Python 3.12 interpreter you checked in Chapter 1 wherever a command says python. Run the first command below and check that its path ends in ch03/start.

The second runs the finished example against a temporary card. Follow the three words after W1. At which word has a person agreed to the change? At which word has the tool returned from writing the card?

```bash
python lab.py check-start
python lab.py demo 3.1
```

```figure id=3.1 src=events
Follow one action ID through the write. Which result is still missing?
```

A **session log** is a file to which the program adds a record each time something happens during a session. Read Figure 3.1 from the proposal toward the empty spot for the test. Even if a test later fails, each of the earlier events still happened.

You'll add the failure at the end. The file format is called JSON Lines, or JSONL. Each line holds one JSON object.

W1 identifies one action within this session. Sessions have their own IDs and can each contain a W1. You'll need both IDs to show someone a particular write.

Imagine keeping just one dictionary and replacing its status each time the tool does something. The last value might be written. Could you tell whether someone refused an earlier request? With a separate line per event you can go back to the request and see each decision.

Counting lines gives you a count of recorded events. To count the writes recorded for W1, look only at rows whose action is W1 and whose kind is written. Even that count has a limit. The machine could stop between changing the file and recording the result.

Open start/session.py. The companion supplies the imports and a digest function. A digest is a value calculated from all the bytes in the file.

We can keep this value with a proposal and compare it with a freshly calculated value when we come back. Recovering the words on the card requires the actual file. In append, replace the unfinished function body with the one in Listing 3.1. Notice where the newline goes.

```listing id=3.1 file=ch03/end/session.py region=append
```

Start with the Python dictionary for one event. Turning it into JSON makes text with quoted keys and string values. Encoding the text gives the program bytes it can write to a file. Adding the newline gives the next reader a way to find the end of the event.

Keep each object on one line. Pretty-printing the fields on separate lines would give the reader several pieces to interpret separately. Reading the entire file as a single JSON object would give the opposite problem. A second object would appear after the first had already ended.

Opening the log in append mode places new bytes after the existing ones. The program flushes its own buffer and asks the operating system to synchronize the file with storage before it returns. This workshop gives each session a single log writer.

At the system prompt run the following commands in order. The test checks the sequence produced by your function. The second command creates the card you'll use after the demonstration.

```bash
python lab.py test 3.1
python lab.py prepare interrupt
```

Copy the session ID and open the printed card path. Open events.jsonl alongside it in the same folder. Record the first line of the card and count the lines in the log.

The proposal already contains digests for both versions, even though the card still says waiting. Later, reopen the card to read it from disk. Saving an old editor tab over it would turn an observation into another edit. Leave the files as they are while you build a reader for the log.

## 3.2 Reconstruct a session with /sessions and /trace

Suppose your colleague reads half a page of events before leaving for a meeting. A pencil mark shows where to continue. What else will they need when they return?

If they want to know which requests are still open, they'll need the list they had worked out by the time they reached the mark. A **checkpoint** pairs the state accumulated so far with the byte position where reading should resume. A position belongs to one particular history. Replacing the log with another file makes yesterday's mark unreliable.

Run the completed reader once. It tries to open a missing card and records the resulting exception with the action. The display includes the name of the exception and the operating system's explanation.

The demonstration finishes successfully. You're reading an earlier failure recovered from the log. A final, incomplete line follows the failure in this example. Decide whether that should prevent you from reading the complete lines before it.

```bash
python lab.py demo 3.2
```

```listing id=3.2 file=ch03/end/session.py region=replay
```

In session.py, implement replay using Listing 3.2. Open the stream in binary mode so the position counts bytes. The default position of zero means the beginning of the file.

Seek to the supplied position and read a line. Once you have both a closing newline and an object you could decode, add the event to the results and remember the position after it. Return the saved position along with the events this call read. An empty set of new events is possible even in a file that contains many earlier ones.

Put your finger at the start of an unfinished line. Reading to the physical end of the file moves the stream, but the position you return should still be under your finger. Imagine that another writer finishes that last sentence later.

Starting again at your finger gives you the whole sentence. Continuing from the old physical end gives you only the ending. If you ever need to start appending after an interrupted writer has left a fragment, first preserve the complete prefix in a separate file. Appending a fresh object directly after the fragment would join two different records.

Now consider a line with a newline that you cannot decode. Someone might already have acted on the event it was meant to describe. Skipping ahead could hide a refusal and leave you with a plausible-looking history.

Stop and report where the bad line begins. For the workshop's damaged middle line, you can calculate that position yourself. The first line holds an opening brace, a closing brace and a newline.

Those three bytes occupy positions zero through two. The next line starts at byte three. Try the same calculation with an accented letter encoded in UTF-8 and you'll see why counting visible characters isn't a reliable way to find the next byte.

```bash
python lab.py test 3.1
python lab.py test 3.2
python lab.py damage tail
```

The first two commands exercise your writer and reader. The last makes a damaged copy of the session you prepared in Section 3.1. It removes the final two bytes of the copy.

If the proposal was its only row, how many complete rows do you expect? Open damaged.jsonl next to events.jsonl and check the answer against the files. A gap where you expected a result gives you a reason to inspect the card. It tells you only which evidence is available in this copy.

There are two comparisons inside the Section 3.2 test. One compares reading from the beginning with reading the prefix and then the added records. Check the order and IDs as well as the count.

Reading an approval twice could still leave the same last event on screen. The other comparison places an invalid line between two good ones and expects an error naming byte three. If your test fails after printing the missing-file error, check the handling of a complete but invalid line.

On paper, put a proposal, a review and a refusal in three boxes. Draw your checkpoint immediately after the first box. At that position your list has one open request. Read the remaining boxes and cross off the request at the refusal.

Now imagine receiving the final empty list together with the earlier position. Each item is genuine, but they describe different moments. If a resumed history disagrees with a full read, check the session ID, the saved byte position and whether the saved state already includes the line just before that position. On these small files you can read from zero to check your answer.

## 3.3 Implement /resume without repeating a write

Before you run the demonstration, imagine two outages. In the first, the machine stops just before it writes the card. In the second, it stops just after writing the card but before it records a result.

The last log entry could be an approval in both cases. Open the actual card in each imagined scene. What difference would let you choose your next action? Run the demonstration from ch03/start and compare its recommendation with your answer for a card already at the target version.

```bash
python lab.py demo 3.3
```

```figure id=3.2 src=versions
Compare the card you found with the proposed before and after versions. Which branch authorizes an immediate write?
```

All three branches in Figure 3.2 require a decision before anyone writes. If the card matches the original version, submit a new proposal. If it matches the target, look for a test result and request a fresh test if one is missing. If it matches neither, stop and inspect the difference.

The comparison assumes the two proposed versions differ. A proposal to replace a file with identical content would give you no way to distinguish those versions. Also look for a refusal first. An original card can remain on disk long after someone has closed the request.

```listing id=3.3 file=ch03/end/session.py region=resume
```

Implement resume in session.py using Listing 3.3. Start with the latest proposal and collect the event kinds for that action. Work through the decisions in order. In the terminal, test your function.

Then interrupt your own prepared session using the commands below. Answer yes when asked to approve the W1 write. This command deliberately stops after logging the write and before any test of the card. Keep the session ID from Section 3.1.

```bash
python lab.py test 3.3
python lab.py interrupt
```

Close that terminal. In a new system terminal in the same ch03/start directory, run the next command. Wait for the session> prompt before entering slash commands.

```bash
python lab.py
```

Enter /sessions. Find the ID you wrote down. Enter /resume followed by a space and that full ID.

Then enter /trace followed by the same ID, a space and W1. You'll see the events that belong to this write. Reopen the card and compare it with the proposal.

Your write happened once in this run. There's no passed event. The workshop function test you just ran exercised your recovery code. A colleague waiting for a test of the changed project still needs one.

For comparison, enter /exit to return to the system terminal. Run the following commands and save the new ID printed by the first. In the assistant enter /trace followed by the new ID and W1.

Read the failure in its original words. You have now seen two actions called W1 in two folders. What would happen if a colleague received only the action ID?

```bash
python lab.py prepare failed
python lab.py
```

Try a recovery from memory. Leave the assistant with /exit. Create a fresh scene below, save its ID and enter yes at the write prompt.

Close the terminal after the script finishes. Open another in this same start folder and run python lab.py. Preparing another scene before you return would change the default session.

```bash
python lab.py prepare interrupt
python lab.py interrupt
```

```text
/sessions
/resume
/trace
```

These queries work as written at the session> prompt. With no ID, the assistant uses its current session. Compare the listed IDs with your note.

In the trace, find the write and follow its action ID back to the proposal. If you see just a proposal, compare the selected ID with the one you saved before doing anything to the card. The project test needs its own approval. This small assistant offers a recovery recommendation and has no command for running that project test.

```text
/resume wrong-session
/sessions
/trace
```

The first query prints unknown session. The other two still work in the same assistant. Check a copied ID for a missing prefix or extra punctuation.

If the directory isn't listed, use /exit and run the starting check again. Two extracted copies can have the same ch03/start path ending and independent histories. If an explicit trace query for an existing session gives no rows, remove the action filter and try again. An empty selection tells you only that the filter found no match.

Consider one more variation before handing over your note. After the write, someone adds a comment to the card. The first line still says ready, while the digest covers the comment too.

Preserve that change and inspect it before proposing another edit. Conversely, a card now identical to the original might once have been changed and later restored. State what the current bytes show and which writes the log records. Your colleague can check those claims separately.

## 3.4 Try another plan with /plan and /fork

You've decided to filter the tickets by project and then check their status. A colleague wonders whether inspecting their labels would explain the discrepancy. You'd like to try writing down that sequence while keeping the original plan.

A **session fork** gives the new plan a starting point in the existing history and identifies its parent. Picture copying a sheet of instructions with a file address written at the top. You can circle different steps on each sheet. Following the two addresses still takes you to the same file.

```figure id=3.3 src=branches
One plan adds a label check. How many copies of card.txt can the two plans open?
```

Follow both paths in Figure 3.3 until you reach the card. Leave the assistant with /exit. Open session.py and finish fork. Return a dictionary whose parent field holds the parent's ID and whose plan field holds list(plan).

This creates a new list containing the steps in order. Run the completed demonstration and then the test of your own function. Count each plan's steps in the output. Which line of your implementation allows their lengths to differ?

```bash
python lab.py demo 3.4
python lab.py test 3.4
```

In this test the parent starts with two strings. The child gets the same two strings in order, then adds a third step. Try tracing what would happen if the plan field simply held the original list.

The append would have only one list to change. When the test counted the parent's steps, it would find three there too. Copying the list works here because each step is a string and changing the sequence means editing the list that contains it.

Return to the system terminal in start and run python lab.py. This time keep that process open until you've checked both plans. The card and log are files on disk. Plans live in this running program's memory.

Enter these three commands at its session> prompt. The second queries the text you entered in the first. Copy the parent ID at the beginning of the response. The third creates the child and prints the path of the card it shares with the parent.

```text
/plan filter the project then check status
/plan
/fork
```

Before changing anything, predict which ID will appear when you next query the plan. Enter the two commands below in the same window. Keep the ID as well as the text in your notes.

When two plans begin with the same wording, the ID helps you tell whose steps you're reading. The shell stores the words after /plan as one line of instructions. The test above used a list with separate steps to expose a mistake that replacing a whole line can easily hide.

```text
/plan filter the project then inspect labels
/plan
```

Now return to the parent without retyping its ID. The fork kept the original target directory. In this workshop a bare /resume selects the session associated with that directory. Ask for its plan before exiting the assistant.

Compare the ID with your first note and check what comes after filtering the project. If you already left the program, restart it and repeat both sets of plan commands. Your earlier card and its log will still be there. The new process needs you to enter the plan text again.

```text
/resume
/plan
/exit
```

Suppose two people now want to implement their plans. One writes the card. The other reaches the same file with a proposal based on its earlier contents. Opening that file again and inspecting the log lets the second person identify which assumptions changed.

If both people need to try edits at the same time, give them separate target directories first. You can decide whether a fork serves the immediate task by pointing to the thing each person needs to change. For comparing the order of two checks, the two lists you just inspected suffice. For comparing two versions of the card, count the actual file paths in the fork output.

## 3.5 Hand over a session without its conversation

Back in the system terminal in start, run the first command below. It creates a fresh session, records a refusal and prints an ID and a card path. Give those two items to a colleague.

Ask how many requests are waiting for their approval. Someone who sees waiting on the card might assume they ought to sign off on a write. Have them open the assistant with the second command and inspect /trace followed by the session ID and W1 before they answer.

```bash
python lab.py preflight rejected
python lab.py
```

```figure id=3.4 src=handoff
Follow the session ID to the refusal. Which approval could the next operator inherit?
```

Cover the final step in Figure 3.4. What would you have to do if the team still wanted the change? The refusal closed that proposal.

There are zero pending requests. A new operator who wants to continue has to make a new proposal and get a decision on that proposal. The example has no facility for transferring an operator's permission to someone else.

Enter /exit and run python lab.py test 3.5 after finishing the four functions. The test marks a checkpoint just after proposed. Later it adds reviewed and rejected.

An operator who consulted only the saved state could still believe the proposal was open. Read the new events in order, starting at the saved byte position, and join them to the events already read. The final event closes the request. The card can still say waiting because neither reviewing nor refusing the proposal changes its contents.

Here is the recording of the five demonstrations in sequence. Each uses a fresh temporary directory. The third line gives a decision for a different card from the one in the fifth. Read each alongside its own exercise before trying to tell a story that connects them.

```output trace=restart.json
```

### Give your colleague two plausible sessions

Keep the ID of the written but untested card from Section 3.3. If you need a fresh one, run python lab.py prepare interrupt, save its ID, run python lab.py interrupt and approve W1. Then run the commands below to create a second session and open it.

Note this new ID separately. Give your colleague the first ID while leaving the assistant pointed at the second session. Ask them to decide which card still needs a test without changing either card.

```bash
python lab.py preflight rejected
python lab.py
```

A bare /resume gives sensible advice for the default session. Check whether it answers the question on the slip. Ask your colleague to list the sessions, then enter /trace with the requested session ID and W1. Make three columns on paper for the latest event kind, the actual first line of the card and the next action.

Fill them in for each ID. Swap slips and see whether you can reproduce the decision from the first two columns. If someone reports “finished,” ask which event records a successful test. If someone reports “never started,” ask whether anyone explicitly refused a proposal.

A handoff can be quite short. Identify the extracted project, session and action, give the version you found on disk and say which evidence is still missing.

For the failed read, tell the next person how to retrieve the original error. For the written card, they should be able to locate both the target contents and the end of the recorded events. They can then ask for the right test without relying on your recollection of the conversation.

### Close the book and decide

Leave the assistant with /exit. In ch03/start run python lab.py test all, then python lab.py save-part to save your session.py for the later build. Stay in that directory and run the independent exercise below.

It prints three temporary directories in a shuffled order. Keep the program waiting at its prompt while you examine one of those directories in your editor. Read the card and log, decide what should happen next and count the recorded writes. Put both answers on paper before entering the directory number to check them.

```bash
python ../../solutions/ch03_ex1.py
```

For a second challenge, place your checkpoint after proposed and work out what happens when two more events arrive. Which piece of your saved state do you need before reading the extra rows? Compare your answer with python ../../solutions/ch03_ex2.py from the same terminal.

You can now preserve a growing history for a colleague and recover enough of it to choose the next action. Chapter 4 asks a different question about that history. How much of it belongs in the next request to a model?
