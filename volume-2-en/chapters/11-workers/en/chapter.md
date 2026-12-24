## 11.1 When is one assistant enough?

One colleague wants a terminal command that lists tickets she can start today. Another wants a board that also shows which tickets are waiting and what blocks them. You could give each view to a different assistant. But who gets to change the line of Python that decides what counts as ready?

TaskFlow, the small ticket tracker in the companion ZIP, already has a rule for that. Take the Web project. Ticket T5 is open and ready to start.

T8 is open too, but it depends on T5. Both colleagues ought to see T5 in their ready list. Only the colleague using the board needs to see T8 and the reason for the wait.

You can start here with the extracted companion, Python and Git. This edition used Python 3.12.12. Open a terminal in the companion folder containing the numbered chapter directories. Run the following commands. If your Python command is called `python3`, use it throughout.

```bash
cd ch11/end
python lab.py compare-plan
```

The program prints two choices. To decide which fits the job, draw two columns on paper. On the left write the files each person expects to change.

On the right give an input you could use to check that person's work. Put Web in both rows. You want to compare what two colleagues learn about the same tickets.

Suppose both people intend to edit the function called `ready` in core.py. Ask one person to settle the rule and demonstrate it on those tickets first. The other can write a view once they know what the function returns. Giving each person a separate directory would let both edits succeed. You could still end up with two incompatible meanings of ready.

Now give the terminal assistant cli_view.py and the board assistant board_view.py. Agree that the terminal view returns a list of ready IDs. The board view returns a pair with the ready list first and the waiting list second. Keep the project argument on both views. Tomorrow someone will ask to see API tickets, and the project name must travel all the way to the query.

Both views read from the same core functions. Those functions handle the data and its order. Neither view needs to change them for this job.

You can give the assistants separate working directories based on the same Git commit. Each directory, called a worktree, holds a checkout for one branch. Each assistant can check a change against the same starting rules.

Try one change to the agreement before dispatch. Suppose the board owner now wants a different priority order for every consumer of the ready list. Circle the shared function on your paper. Ask for an example of the old and new orders, make and test the shared change, then start the two view branches from that commit. The files people need to write tell you when the work can split.

## 11.2 Give one worker a task

Keep the terminal in ch11/end. Start a fresh practice repository, then open the assistant.

```bash
python lab.py init
python lab.py
```

The first command prints absolute paths for cli, board and main. Copy those paths before doing anything else. The three directories are siblings in a new temporary folder. The second command opens a prompt called `workers>`. Enter the four lines below there, one at a time.

```text
/tasks add cli
/tasks run serial
/agents
/tasks
```

A **task card** records a piece of work the parent can assign and check. Here the name cli identifies the task and the branch where its result belongs. The target is cli_view.py. The acceptance command is `python check.py cli`. At registration the parent saves the starting commit, the identity of that worktree directory and a digest of the target file's contents.

Find the word `write` followed by a request ID beginning with W. Leave that request pending. Open a second terminal in the printed cli directory.

Run `git status --short`. A clean worktree produces no lines. How can the parent already have a request to change a file when Git sees nothing to report?

```figure id=11.1 src=ownership
Follow the proposed change from top to bottom. Who can put the new text in the branch file?
```

The middle box in Figure 11.1 is a **subagent**, a worker that takes an assignment and sends a result back to its caller. This one runs in a separate operating system process. Its action is fixed locally, so you can investigate the handoff without a model account. It returns proposed file contents. The parent still owns the terminal and decides what to do when you approve an action.

Suppose someone takes over your keyboard. If all you tell them is “cli finished,” they might report a passing check. From your second terminal, look one directory above the cli worktree and open workers.json in an editor. Under tasks, find cli.

Read the phase and request fields together. One says which action is waiting. The other identifies the particular permission the operator must give.

The process ID has its own field. The child can exit before the operator acts. The parent already has the proposed text, called the candidate, and keeps it with the pending task.

It can show you that text after the child has gone. The number attached to the child identifies one run of a process. The W number identifies an action you can approve.

In the second terminal, still in the cli worktree, run `git rev-parse HEAD`. Compare the result with the head field on the card. They tell you which commit the task began from. Someone could edit a file without making a new commit.

The commit would still match while the contents had changed. This is why the parent also checks the file digest before it writes. Keep the absolute path with those observations. A later practice repository will have a branch named cli too.

## 11.3 Choose what the child receives

At the first terminal's assistant prompt enter `/context`, then `/diff`. The first command gives the target filename and acceptance command. The second compares the branch file with the returned candidate.

Find the line that changes the title from Draft to Ready. Then find the line that replaces an empty list with a call to `ready(project)`. Only the second change connects the ticket rule to the contents of the terminal view.

Open the drafts directory beside main in the second window. Its cli_view.py and the file of the same name in the cli worktree have different jobs. You can prepare text in the draft. The branch file is the target of a write. Once a child returns its candidate, editing the draft cannot change the text the parent already holds.

Try preparing your own candidate. Type `/exit` in the first window. From ch11/end run the following commands and keep the new paths.

```bash
python lab.py init
python lab.py draft cli
```

Open the draft at the path printed on the last line. Replace its contents with this version and save.

```python
from core import ready

TITLE = "Ready"

def view(project):
    return ready(project)
```

Run `python lab.py` from ch11/end. Enter `/tasks add cli --draft`, then `/tasks run serial`. The parent reads your draft for this task and prepares a small Python dictionary with a role and a candidate. The child receives that dictionary and one end of a pipe. A pipe lets one process send a message that another process can read.

```listing id=11.1 file=ch11/end/workers.py region=propose
```

In Listing 11.1, read the three items inside the call to send. The child returns its role, its own process ID and the proposed source. Its input dictionary holds no draft for the other task and no transcript from the operator's terminal. The small input helps you control what gets passed to each worker. The process itself still runs under your local system account.

Enter `/diff`. To approve, type `/approve`, a space and the W number shown for this write, then press Enter. In the second window open the new cli worktree and run `git diff`. Now you can see a change in the branch.

Back in the first window, enter `/diff` again. Find the word test and its fresh ID. Approve that request and find `PASS content cli`. In the cli worktree, run `python check.py cli` to check the file independently.

Try distinguishing the two children's inputs. Exit, run init again and use `python lab.py draft board` to locate the new board draft. Add a recognizable Python comment there and save. Reopen the assistant.

Register only cli and run serial. Read its context and diff. Then register board and run serial again. Select board with `/tasks select board` and look for the comment in its diff.

If you cannot find it, check the draft's directory and when you saved it. Registration records the target's starting state. Dispatch reads the draft. Later edits cannot travel back into a message that has already arrived.

Add another comment after dispatch, save the draft and read the pending diff again. Which comment could the operator's current approval put into the branch file? Exit the assistant before starting the next experiment.

## 11.4 Collect two proposals and approve them separately

In ch11/end run `python lab.py probe queue`. Note the two roles and their process IDs. If board finishes first, its candidate must still go to board.

Figure 11.2 shows two separate pending requests. Arrival order can vary with the way the operating system schedules the children. Each message carries its own task identity.

```figure id=11.2 src=queue
Both workers returned proposals. After you approve one write, which request is still waiting on the other task?
```

Switch from the finished example to your implementation. From ch11/end run `cd ../start`. Open workers.py here and keep the description at the top. Add the following imports immediately below it.

```python
import multiprocessing as mp
import os
from multiprocessing.connection import wait
```

Add the top-level function from Listing 11.1 above the unfinished collect function. The operating system starts a fresh Python process for each card. The new process must be able to import its target function from this module.

Replace the unfinished collect function with your implementation. Ask Python for a process context using `mp.get_context("spawn")`. For each card, call `ctx.Pipe(False)`.

Picture two children handing in their work. The board draft arrives first. You want to read it now, even though you assigned the terminal task first. Give each child its own one-way pipe.

Draw two rows on paper, one per child. In each row put the process beside the end of the pipe you read from. That's one entry in pending. The child gets the writing end. Once it starts, close the parent's copy of that end.

Now circle the board reader. Read its message with recv. Close that reader and use join to wait for that child to exit. Cross out the board row. Which process still needs your attention?

For serial dispatch, receive one message, close its reader and wait for its child to exit before starting the next one. For parallel dispatch, start the children first. Use wait to find a reader with a message, remove its pair from the pending list and collect its result. Return the received messages. Compare your implementation with Listing 11.2, including the indentation of the final call to finish.

```listing id=11.2 file=ch11/end/workers.py region=collect
```

Cover that last call for a moment. In serial mode the first child starts and the parent immediately calls finish. While the parent waits for the first response, the second child has yet to start.

In parallel mode the parent skips that call inside the loop. By the time it reaches the last line, both children have their own writing ends. If the parent returned the results there without calling finish, how many messages would it have read?

Look at the two lists again. The process beside a reader tells you whom to join. The role inside the message tells you where the draft goes. Would the first reply still land in the right file if the CLI worker finished last?

If your code hangs on the first card, check which end of the pipe you gave the child. Check that the process target is the function itself and that you call start on the process. Then inspect the order of recv and join.

A child sending a long message may need the parent to read before it can finish writing. Waiting for that child to exit first can leave both processes waiting. Listing 11.2 uses finally to close the reader and join its child even if receiving raises an error.

In ch11/start run the three commands below. The first checks that both roles return matching candidates from distinct processes. The second creates a fresh practice pair bound to this start directory.

```bash
python lab.py test all
python lab.py init
python lab.py
```

At the assistant prompt, enter the following lines.

```text
/tasks add cli
/tasks add board
/tasks run parallel
/tasks select board
/diff
```

Approve board's write using its displayed ID. Check the new phase and approve its test. Select cli and repeat.

The recorded example approved cli first. Compare the final phases by role. Your request numbers and process IDs may differ.

```output trace=pair.json
```

Try reversing the approval order on a fresh pair. Exit, run init, reopen the assistant and register both tasks again. Run parallel. Write cli and board on separate lines with space for their write and test IDs.

Use `/tasks` to fill in the requests that exist so far. Select cli, read its diff and approve just that write. If you hand the keyboard to someone now, what would their approval do?

Read the phase and ID at the end of the new diff. Once the text on disk matches the candidate there may be no changed lines to show. A test can still be pending. Update just the cli row on your paper. Board keeps its own write request until someone selects board and approves its current ID.

The two rows in Figure 11.2 track approvals for distinct files. Suppose each worker also needs a call to the same model account. A **reservation** sets aside credit from the shared balance for one named task. Add a budget column beside your two rows and see what happens when only one credit remains.

## 11.5 Who gets the last model call?

Keep both tasks registered and enter `/usage`. Imagine two workers each need one more model call, and the team has one call left. If each worker receives a private copy of the current balance, each can see a whole call available. It takes no arithmetic mistake to spend the same credit twice.

The parent handles reservations in this lab. You have one simulated credit. On paper, put a demand of one beside each role. Predict who can take the credit when you enter these commands in this order.

```text
/usage reserve board
/usage reserve cli
/usage
/usage unknown board
```

After the first request, look for board as the holder. The parent has moved the public balance to zero and recorded board's budget as reserved. After the second request, cli shows queued. The first display tells you how each role stands. The public balance tells you how many new calls the parent could allow.

| Moment | Shared credit | Board | CLI |
|---|---|---|---|
| After board requests credit | 0 | reserved | available |
| After cli requests credit | 0 | reserved | queued |
| After board reports unknown usage | 0 | unknown | queued |

Compare that display with `/tasks`. You can have a worker waiting for permission to write even while its simulated call is queued. A reservation grants no right to modify someone else's file. Conversely, approving a file write does nothing to refill the common call balance. Which display would you read if a colleague asked whether cli's proposal was ready for inspection?

The last usage command models a lost response. Suppose a service received a request, but the connection broke before the response reached the client. An empty local response gives you no way to tell whether the service handled the request and charged for it.

Look for unknown beside the holder and frozen in the shared record. The available balance stays at zero. Try reserving for cli once more and inspect both records.

Exit the assistant, then run `python lab.py` again from the same ch11/start directory. Enter `/usage`. The frozen state survives closing the program because the parent saved it with this pair. Identify the task whose usage needs reconciliation. You can hand that name and the outstanding balance to the next operator without guessing what the missing response would have said.

To run the comparison in the opposite order, exit again, run `python lab.py init` and reopen the assistant. Register cli and board before requesting credit, this time giving cli the first turn. Check the holder.

Initializing the lab created another practice pair with its own simulated balance. These commands make no external calls. The new pair lets you compare orderings while the old pair still records an unresolved charge.

## 11.6 Repair the failed task

From ch11/start, exit the assistant and initialize a fresh pair. Run `python lab.py draft cli` and open the file named on the last line. Change its return statement to `return ready(project) + ["T6"]` and save. Leave the board draft as supplied. Reopen the assistant, register the two tasks with `/tasks add cli --draft` and `/tasks add board --draft`, and run them in parallel.

Select each role in turn, read the diff and approve its write and its test. Find the expected ready list in the failed cli check and the extra ticket in the observed result. One worker returned the text you gave it perfectly. Its proposal still produced an incorrect view. A successful delivery and a successful content check answer different questions.

In the second terminal, open the printed board directory. Run `git rev-parse HEAD`, `git diff` and `python check.py board`. Keep those results visible. Return to the assistant and select cli. You want to try another version without disturbing the board change your colleague just checked.

Edit the cli draft again. Remove the extra list from the return line and save. Leave the target file in the cli worktree as it was after the failure.

At the assistant prompt enter `/tasks revise`. The parent checks the original directory instance, the commit and the digest recorded after the failed version was written. If they match, it reads the revised draft and queues another write.

Read `/diff`. You should be comparing the faulty branch version with your correction. Try the old write ID first and read the rejection. Then approve the current write, read the new test ID and approve the test.

From their respective worktrees run `python check.py cli` and `python check.py board`. Compare board's commit and diff with the ones you kept. Its passing result now has a filename and a particular state on disk attached to it.

Try one variation in a fresh pair. Repeat the failed cli run. Before requesting the revision, open cli_view.py **in the cli worktree** and add a blank line. Save it.

Correct the draft as before and request a revision. Read the words `Baseline changed` and use `git diff` in the cli worktree to inspect the target. The blank line can leave the program's output unchanged while changing the file digest. The scheduler cannot decide on your colleague's behalf whether that edit should disappear.

Keep that pair available for inspection and use a fresh pair for recovery practice. When a correction seems to have vanished, first locate the file you edited. Saving the draft changes the proposed text on disk. Requesting revision captures it for approval.

Approving the write puts it into the worktree. Approving the test runs the checker against that file. Stop between any two of those actions and you have a different answer to “What version did we test?”

## 11.7 Cancel and recover work on both branches

In ch11/start initialize a new pair and reopen the assistant. Register cli and board. Enter `/tasks cancel cli` before `/tasks run parallel`, then inspect `/tasks`.

Only board should have a pending write. The parent waits until it has collected the batch before it returns to its prompt. You can cancel a card before dispatch or withdraw a pending proposal after dispatch.

For the restart experiment, exit, run init once and reopen the assistant. Register both drafts again. In the second terminal return to the **same ch11/start directory** and run the following command.

```bash
python lab.py interrupt pair
```

Once the second window says Ready, run `/tasks run parallel` in the first. Confirm that both writes have arrived. Select cli, read its diff and approve its write.

The assistant closes and you get the system prompt back. One target has changed and still needs a test. The other task is still waiting to write.

Use the paths printed by this run of init. In each worktree run `git diff`. Beside main, open worker-events.jsonl and read the last approval and the phases recorded for both roles.

On paper give each role its next action. Now run `python lab.py` in the first window and enter `/resume`. Which row of Figure 11.3 matches the tree where you saw a change?

```figure id=11.3 src=recovery
Use the file contents and the last recorded action to choose the next permission for each branch.
```

Select the roles in turn and check the phase and fresh ID with `/diff`. Try the old ID for the selected role before approving the new one. After the rejection, inspect the target again. The old approval cannot authorize another action.

The write you observed before restarting is still on disk. Request the test for the branch that already received its candidate. The other branch needs a write followed by a test.

The second terminal arranged the interruption by leaving a marker in the current practice repository. The first terminal still held the parent process and accepted your approval. If the interruption never happens, compare the main directory recorded in the .binding file of each terminal's lab directory. Running init to find a lost path would bind the lab to yet another pair.

Consider a narrower interruption. The parent records writing just before changing the target. It then records the new digest and queues the test. If the process stops between those records, the word writing alone cannot tell you which contents reached disk. Open the resume branch in engine.py.

For the original directory instance it compares the target with the candidate and with the old digest. Matching the candidate permits a test. Matching only the original digest permits another write request. A third version needs someone to inspect it.

Finish both tasks. In the cli worktree run the following commands after its content check passes.

```bash
python check.py cli
git add cli_view.py
git commit -m "Implement view"
git rev-parse HEAD
```

In the board worktree run the corresponding commands for that branch.

```bash
python check.py board
git add board_view.py
git commit -m "Implement view"
git rev-parse HEAD
```

Keep both commit IDs with their check results. The next chapter creates its own faulty practice branches. You can use this handoff for comparison even though the paths and commits will differ.

### Try it with the book closed

In ch11/start run `python lab.py test all`, then `python lab.py save-part` to preserve your worker implementation. Initialize a new pair, open the assistant and register both drafts. This time run `python lab.py interrupt pair --first board` from the second terminal in ch11/start. Close the book.

Dispatch the tasks and approve board's write. Use the files, event log and current request IDs to finish both branch checks and commit the results. If a colleague sends you a single green screenshot, which two commits would you ask them to identify?
