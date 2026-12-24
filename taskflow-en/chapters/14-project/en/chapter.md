## 14.1 A ticket without instructions

On Monday morning the shift lead opens TaskFlow. Someone has already picked today's tasks. The lead wants one line of IDs in the order the team should take them. Your job is to deliver the small program that produces that line. Tomorrow someone else will run it, long after you close the assistant.

Read one argument aloud: `T7:open:2`. The first field identifies the task, the second gives its state, and the third gives its priority. Every ID is unique.

Each state is either open or done. Priority 1 goes ahead of priority 2. TaskFlow supplies valid records and has already decided which day they belong to.

Make four paper cards. Write T4:open:2 on the first, T6:done:1 on the second, T9:open:1 on the third, and T2:open:2 on the fourth. Keep them in that order.

Set aside the completed card. Make two piles side by side, with the higher priority on the left. Add each card at the end of its pile.

Read the piles from left to right and write down the whole answer. Now restore the original four cards and exchange the first and fourth. Do the exercise again. Imagine someone checking your work by asking only which task the team should take first. Which part of your answer would they miss?

**Stable order** means that items with equal priority keep the order in which they arrived. The digits in an ID play no part in that decision. Imagine dragging T8 onto the board and then adding T3 underneath it. A program that tidies the board by ID can still deliver every task exactly once. It has lost the decision you made by dragging one card ahead of the other.

### Who uses each result?

The Python entry point is `today(items)`. TaskFlow passes a list of strings and expects a list of IDs back. A person at a terminal passes positional arguments and expects a line of text. Put a single space between adjacent IDs. When there are none, print the word EMPTY on a line of its own.

Write “function” and “terminal” in two boxes. Imagine that someone has just completed the last open task. What goes in each box?

A Python loop should be able to go straight through the returned list and take no action. Give it the string EMPTY and the loop will visit five letters. Print two square brackets at the terminal and the shift lead will wonder whether they opened a debugging screen.

The name today invites a question about the clock. Suppose the shift starts before midnight on your machine and after midnight on a colleague's. Inspect the fields again.

Where could the program find the date of a task? The upstream selection already answers that question. Given the same arguments, your component should give the same answer on Friday as on Monday.

Ask someone to pick different IDs and calculate the answer independently. Have them keep both the input and their answer outside your exercise directory. Working alone?

Fold the paper and leave it folded until you decide the file is ready. The assistant gets the ticket. The person receiving the program gets to try a case the author has never seen.

Write a two-line acceptance rule for tomorrow's shift. Replace “handles priority correctly” with instructions someone can follow with the source file closed. Which pile comes first?

Which end of a pile gets the next card? Which result should someone see if both piles stay empty? Keep that rule with the ticket and leave the sealed example with its owner.

Try reading the acceptance rule once as the shift lead. Suppose you see three IDs and want to know why a fourth disappeared. Find that card in the original four and point to its state.

Now read the rule as the upstream programmer. If the first item in your returned list contains a colon, what has crossed the boundary? You asked for an ID and received at least part of a record.

You can check that distinction without knowing how the assistant might implement the function. Lay the four cards face up and cover everything after the first colon on the surviving cards. The visible pieces are exactly the values the next component should receive. Uncover the cards when you need to justify the order.

## 14.2 Give the installed assistant the ticket

Start at the root of the companion repository. The exercise directory contains no assistant package. You want the command you installed in Chapter 13 to take a job outside its source tree. Enter the path to your installation record when the checker asks for it.

```sh
cd ch14/start
python lab.py check-start
```

Copy the absolute command path the checker prints. If your terminal has another Python environment active, the absolute path lets you choose the installation you checked. The empty today directory is the delivery target. Git does not track empty directories, so the checker creates it if necessary. If it already contains work, keep that copy and begin with a fresh start directory.

Run `python lab.py test` once before asking for a proposal. Underline the missing filename in the first failure. Keep this report.

If a later failure shows two different lists of IDs, the component ran and gave an answer.

Choose the offline exercise or a live session. For offline practice, start the verified command directly. For a live session, use the setup in Section 2.3 and add `--live` to the same command within your approved budget. Use separate fresh directories if you try both. If the live session produces no proposal you can review, record where it stopped.

Give Edualc this ticket. Save the hints until after your first delivery decision.

> Create today/main.py. Expose today(items) for valid ID:state:priority tokens. Return every open ID, priority 1 before 2. Keep input order within each priority. The CLI prints the IDs separated by one space, or EMPTY when none remain.

Read Figure 14.1 from the bottom up. Follow a proposed change through your decision and into a file that a test can read. At delivery time you can follow the same trail backward from the result.

```figure id=14.1 src=handover
Trace the tested file back to the proposal that produced it.
```

### Where to stand when you start

Look for three names in the exercise directory. The installed assistant reads exercise.txt to identify the exercise. The checks directory holds the external criteria.

The today directory holds the program you want to deliver. Stay beside exercise.txt while you work. If you enter today before starting the assistant, it loses the registration for this exercise.

Try covering the target directory with your hand. Could another author start from the remaining materials? Now imagine taking away everything except today/main.py.

Should the recipient need a model account to display the queue? You can test this promise directly. Once the file exists, its caller should need only Python to run it.

Write down the mode when the assistant starts. The offline script can produce the same proposal sequence again, which lets you refuse a proposal and practice reviewing it a second time. In live mode the model might respond to the whole ticket with an explanation. An explanation leaves the target empty. Copying its suggestions into a file yourself would change who performed the write.

If that happens, record that you received an explanation and still have no proposal to approve. You can then decide whether to spend any remaining budget on another request. A successful offline recording in the next directory says nothing about what happened during that exchange.

Before your first approval, answer two questions on paper. Which file would this change? What would happen if you ran it?

Locate the path in the diff header. For the second question, read from the imports through the last line. Importing a function also executes statements at module level. A correct destination alone cannot tell you what those statements do.

Record your decision in two sentences. Identify the change you accepted or refused, then point to the line that informed the decision. If you cannot fill in the second sentence yet, leave the proposal open and read it again. Close the book here and work until you think the file is ready to hand over.

Imagine reviewing two plausible proposals. One creates a file beside the exercise registration and another creates a file inside today. Both could contain the same Python. Only one gives the recipient the promised path.

Conversely, a proposal can use the promised path and print a paragraph of explanation before every answer. Review the path and the output statements independently.

Keep the initial missing-file report nearby while you make that decision. If the report still names the same missing file after a write, compare its expected path with the path in the approved diff. Changing the sorting logic would do nothing for a checker looking in a different directory.

## 14.3 Which failure belongs in the handoff?

You can refuse the first proposal. Read the entire file that would run. The program needs positional arguments, a way to arrange IDs, and one line of output.

The ticket gives it no reason to connect to a network, read another file, or launch a subprocess. Decide separately whether to write the file and whether to run it. Mark the version you approved on paper.

Pick your first test before looking at Figure 14.2. Put the expected line beside the actual line and circle the first position where they disagree. Keep going through the last ID and compare the lengths. If the first line ends too soon, every ID it *does* contain might look fine when checked in isolation.

```figure id=14.2 src=order
Two inputs expose a check that looks only at the head of the queue.
```

If the order differs, give the assistant the exact input, expected result, and actual result. Imagine taking over a ticket that says only “the sort is wrong.” You would first have to discover which tasks the author used. If your first live version passes, keep that success record. Use a separate offline copy to practice diagnosing a failure.

### Make the failure portable

Draw three columns for the input, the answer required by the ticket, and the answer the file gave. Fill the middle column from the paper you wrote before running the program. If you copy the program's answer there, a second run can agree perfectly with the first while both violate the ticket. An ID sort gives the same wrong answer quite reliably.

Change one thing in the input. Exchange two tasks with the same priority and leave every other string intact. Predict which output positions may move.

If the result stays exactly the same, that observation narrows your search. If the priority 1 task at the front also changes, inspect the inputs side by side. Did you change a digit after a colon while moving a card?

A traceback can fill the screen. Read up from the end until you find the assertion involving your two lists. A missing file means the program never reached the agreed destination.

Unequal lists mean a function produced something you can compare. An abnormal process exit points you back to the command and its arguments. Give the next person the first difference you could locate.

When requesting a repair, identify behavior you have already checked. Perhaps the program drops done tasks, delivers priority 1 first, and handles empty input. Write these observations beside the failing example. When the second proposal arrives, check each observation against its diff. A repair could fix the function and accidentally remove the entry point that prints a line for the shift lead.

Keep the sample that exposed the defect. After the edit, run that case again and look for the specific pair of IDs that should move. Then use its partner with the tied tasks reversed. A program that always places T8 before T3 could satisfy one half of that pair. The other half asks it to respect the opposite choice.

Leave the recipient's paper folded during the repair. The known failing input helps the author decide whether a particular edit worked. The sealed input gives someone else a way to decide whether to accept the result. Once you open it and show its contents to the assistant, it becomes another example the author knows.

When you write the repair note, try reading it with the actual output covered. Can someone calculate the expected position of the second task from the note alone? Then cover the expected output. Can they identify which two positions the program exchanged?

These are different questions. The first checks that you conveyed the requirement. The second checks that you conveyed the observation.

Give the two samples names that say which tied task arrived first. It is easy to exchange the labels when copying two nearly identical command lines. Read each command from left to right once more before sending the report. An accurate expected list beside the wrong input would send the next person looking for a defect in a working version.

## 14.4 Hand the program to tomorrow's shift

A **handoff** gives someone else the file and enough evidence to make their own acceptance decision. Before closing your session, read Figure 14.1 from the top down. Which version did the tests read?

Which approval produced it? What did that proposal change? Tomorrow's operator must be able to follow that trail with your chat window closed.

Deliver today/main.py. Attach the working directory, interpreter version, file version, and check result. Have the recipient place the program in a clean directory. Exchange conclusions only after they have checked both the terminal and the function. If their sealed sample fails differently from yours, keep that input with the report.

### Ten minutes on the receiving end

Put main.py in the fresh directory, take the sender's instructions, and ask for ten quiet minutes. Work from those instructions alone. If a step requires a spoken explanation, write down the missing sentence. Record the interpreter version you see.

```sh
python --version
python main.py
python main.py T8:open:2 T5:open:1 T3:open:2 T1:done:1
```

Cover the sender's results. Judge the two program outputs against the ticket. Swap just T8 and T3 and run the example again.

The first column should stay put while the second and third trade places. If there is a fourth column, check the completed card. Try your sealed example before recording your decision.

Start Python in that same directory to check the function. Inspect both the value and its type. A string could look convincing when printed and still make a poor list for the next caller.

```python
from main import today
result = today(["T4:done:2", "T6:open:1"])
print(type(result).__name__, result)
```

Send back the command, file version, complete observed list, and your conclusion. If the two results disagree, compare versions first, then directories and inputs. Editing the file after it passed calls for a new record. Keep the old one attached to the version it describes.

### Hints for a second attempt

For the first write, start outside today and use `/diff` to read the target and contents. The first `/approve` creates a file. Another create request cannot overwrite it. Use `/verify` to inspect the proposed checks. After reviewing the program, use `/approve-tests` to run them and `/evidence` to inspect the result.

To expose an ordering failure, try two priority 2 tasks with T8 arriving before T3. Sorting by ID and preserving arrival order now give different answers. Insert one open priority 1 task.

Both answers will start with the same item. Try a completed task too. Even a high priority cannot put it back in the queue.

For a correction, inspect `/permissions` and check the target before using `/permissions update` to enable update proposals. Report the observed failure and review the new diff. You still decide whether to approve this write and whether to run the tests. Save both results so the recipient can see what changed.

### My first version swapped two IDs

I used two independent directories. I built a wheel from the Chapter 13 source copy, installed it in another environment, and ran it outside the source tree. Both sessions used Edualc 1.0.0.

In the first directory, `/model` reported script. That source selects a prepared first version or revision according to whether the file exists. It makes no model request.

To reproduce this route, start in a fresh exercise directory, check the installation record, and launch the verified offline command. This abbreviated ticket works in script mode. Use the full ticket from Section 14.2 for a live session.

```text
Build the TaskFlow list for today.
/diff
```

The proposal placed open tasks in two lists. I thought it had the order right until I reached the return statement. Read it as if the two piles were still on the table. Which calls rearrange the cards before the piles come together?

```python
return sorted(first) + sorted(second)
```

Try this mentally with T1, T2, and T3 already in increasing order. Sorting each pile leaves no visible evidence. I reviewed the rest of the proposed file before deciding it was suitable to run. I entered each command separately and read the terminal's response before taking the next step.

```text
/approve
/verify
/approve-tests
/evidence
```

The first result was HOLD. I copied this line from the test process. The left list came from the program. The right list came from the check.

```text
AssertionError: Lists differ: ['T5', 'T3', 'T8'] != ['T5', 'T8', 'T3']
```

In the companion case, T3 arrived before T8. The same faulty version happened to get that one right. Together the two observations told me more than a failure count. The grouping by priority already worked. The repair could leave that part alone.

In the same session I confirmed the update still targeted main.py. I put the counterexample in my request. The script does not interpret that sentence, but the person receiving a failure report needs the arrival order to reproduce it.

```text
/permissions
/permissions update
Keep T8 before T3 when both have priority 2 and T8 arrives first.
/diff
```

The revised return statement removed both sorting calls. Joining the two lists directly preserves the order of their appends. I kept the earlier report and approved the new version and its checks separately.

```text
/approve
/verify
/approve-tests
/evidence
/trace
/exit
```

The second check reported PASS. The five checks covered mixed tasks, reversed arrival order, empty input, all tasks done, and terminal output. The trace identified the versions for the two approvals.

If you still see only the first result, check your last command. Requesting verification records the version to test. Approving the tests starts the process.

### One live run of the same ticket

For an optional live attempt, use a fresh ch14/start. Create .env from .env.example beside exercise.txt and set the key and limit as in Chapter 2. Keep that file outside today and out of your delivery.

I started with another empty target, added `--live` to the installed command, and entered the full English ticket. In the gateway request, the space after Current source was empty. The model had no finished offline file to work from. I reviewed the outgoing text and approved the send. When the reply arrived, I read the proposal before approving the write and the tests.

In this one run, deepseek-flash passed all five checks on its first version. The service reported 108 input tokens and 237 output tokens. The program grouped tasks by priority in a dictionary and appended IDs to two lists. It also kept a set of completed IDs. It filled another dictionary called priority_by_id and never read it.

The ticket guarantees unique IDs. Would you keep all that bookkeeping? I left the delivered file as tested so the recipient could identify exactly what passed. Removing unused code would be a separate edit with a fresh check. This single result gives no pass rate for repeated runs, a different service, or a reworded ticket.

### Open the last slip of paper

I gave both versions one more pair of inputs. A priority 2 task separates two open priority 1 tasks. The second input position holds a completed task. Work out the answers before reading the output. I ran the commands inside each version's today directory.

```sh
python main.py T12:open:2 T8:done:1 T2:open:1 T7:open:2 T19:open:1
python main.py T7:open:2 T8:done:1 T2:open:1 T12:open:2 T19:open:1
```

The repaired offline version and the first live version both printed these lines.

```text
T2 T19 T12 T7
T2 T19 T7 T12
```

T19 stays second. We changed only the arrival order in the second pile. When an example grows too long to check easily by hand, try a small change with a predictable effect. Mark the positions that should move and the positions that should stay put. A card that stays in place can reveal an accidental change to the other pile.

Listing 14.1 shows the public function and the terminal entry point. Follow one task through the file. Splitting preserves its ID.

A completed task leaves before it can join a pile. Each open ID joins the end of its list. The final concatenation moves whole piles, preserving the order you wrote on paper.

```listing id=14.1 file=ch14/end/today/main.py region=*
The terminal and the upstream caller share one function.
```

Run the driver in Listing 14.2 from the finished example directory. It converts the selected records into arguments the component accepts. Leave the driver behind, take only main.py, and repeat the terminal example. You now have a check on each side of the handoff.

```listing id=14.2 file=ch14/end/handoff.py region=*
The driver passes each record's three fields to the component.
```

```output trace=handoff.json
```

Use Figure 14.3 when packing up. If the recipient cannot reproduce your decision, add the particular item they needed to ask you for.

```figure id=14.3 src=cheat-sheet
Check the handoff materials before leaving the session.
```

In Chapter 1 you watched an assistant do something in your terminal. Today you can close the terminal and hand someone a file. They take four tasks from their own slip of paper, swap two, and press Enter again. The IDs change places, just as they wrote down before they ran the command. When the morning shift starts, they know which ticket to pick up first.
