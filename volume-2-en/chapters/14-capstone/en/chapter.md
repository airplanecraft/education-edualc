## 14.1 Turn a change request into two acceptance tests

On Monday morning one colleague needs to pick a ticket to work on. She wants to type a project name in a terminal and read the IDs she can take. Another colleague plans the next shift.

He needs a board for the same project that also shows the tickets still waiting for someone else. They share a task file. By the time they take over, that file may contain different tickets.

Your final assignment is to deliver both views using the assistant you built, then hand the result to someone who has never seen your working directory.

Start a handoff note outside the companion project. Put the change request at the top in terms your colleagues can check. The terminal must print one ready ID per line, or the word `EMPTY` on its own line. The board must open even for a registered project with zero tickets.

Its Ready column lists work someone can start and its Waiting column gives each blocked ID and the ID of its prerequisite. In each list the smaller priority number comes first. Tickets with equal priority keep their order in the source file. A completed ticket disappears from both columns, but its completion can release another ticket.

Draw a terminal window and a board. Suppose two tickets have equal priority and the larger ID appears first in the input. Which ID should your colleague see first?

If a ticket disappears from the terminal tomorrow, could she tell from that alone whether it was completed or became blocked? Mark the other place she could look for evidence. Keep this sheet.

You'll use it to judge the finished program independently of the checks your assistant runs.

Open a system terminal in `ch14/start` in the extracted companion. Use the Python 3.12 development interpreter from Chapter 13, the one with the MCP package from Chapter 7. Run these commands one at a time.

The first prints the launcher's location and interpreter. The second selects the package that passed your joint acceptance run and freezes a copy in a new handoff directory. The third tries to give the capstone a readable but unsuitable project.

```sh
python lab.py check-start
python lab.py select-build --mine
python lab.py probe stale-binding
```

The probe makes a temporary task file containing the warm-up projects. It tries the same project-name check the launcher will apply before you work. The following line is the recorded response. Copy it and your interpreter path into the note.

```output trace=binding.json
```

That file existed and Python could read it. Its project names still belonged to last week's assignment. A check that only looked for a file called `tasks.json` would have let you prepare an excellent change for the wrong colleagues. The probe finishes before any proposed write enters the queue.

If you haven't completed acceptance for your own build, use `python lab.py select-build --reference` for a rehearsal. Write “reference rehearsal” at the top of that record. Reinstallation and the changed-input check work on that route too.

Graduation requires the record from your own accepted build. When you're ready for that run, select `--mine` and initialize fresh worktrees. Keep the handoff paths from the two runs separate.

In the same terminal, create the project and its two working copies.

```sh
python lab.py init-repo --pair
```

Record the printed absolute path for `main` and its starting commit. Open `tasks.json` there. Each outer key names a project. Each four-item row gives an ID, status, priority and prerequisite.

A final value of `null` means the ticket has no prerequisite. An empty array still registers a project. On your sheet make two columns apiece for Mobile, Ops and Archive. Follow each open ticket's prerequisite before you put its ID in a column.

For a tie, mark which row you reached first when reading down the file.

```figure id=14.1 src=registry
Which project would expose an implementation that broke ties by sorting IDs alphabetically?
```

Use Figure 14.1 to choose a possible failure for each project. For example, a program might treat an empty project as an unknown name. Which of your two colleagues would be able to see that happen?

Fold the sheet once you have your predictions. If a prediction changes after the run, leave the old value readable and add the reason beside it.

Find the sibling directories `cli` and `board` beside `main`. Run `git status --short --branch` in each to match the working directory to its branch. Read the starter files and write one work order for each role. Limit each order to one file.

Compare your division of work with the project layout. The terminal role owns `cli_view.py` and the board role owns `board_view.py`. Both can proceed once they agree on the project argument and the form of each result. If they need a change to a shared data structure, resolve that question in a Chapter 12 practice copy before starting from the clean capstone baseline.

Choose which proposal you would review first if you only had time for one. Write its name and the state you expect to find on each branch if you stop immediately after that write. You'll have a chance to test that prediction across a real process restart.

## 14.2 Write two candidates outside the worktrees

Keep the launcher terminal in `ch14/start`. In your file manager, go to the parent of the printed `main` directory. Make a folder called `drafts` beside `main`, `cli` and `board`. Copy `cli/cli_view.py` to `drafts/cli_view.py` and `board/board_view.py` to `drafts/board_view.py`.

Open the two copies in your editor. Check the full path in the editor before saving. Later, you will authorize the assistant to copy your proposal into its assigned worktree. Editing a worktree directly would make that first write impossible to distinguish from your own.

A separate editor window for the drafts helps when the tabs have identical names. Leave the project files available for reading in another window. After you save a candidate, `git status --short` in its worker tree should still print nothing.

Empty status here tells you something quite specific. The proposal can already exist in full on your desk while the file under review remains at its starting version.

Read `core.py` in the project. It supplies two functions. Give `ready(project)` a project name and it returns an ordered list of ready IDs. Give `waiting(project)` the same name and it returns an ordered list of pairs.

The first item in each pair is the blocked ID and the second is the prerequisite. Both functions read the current task file. Next read the places in `main.py` that consume these results. Look for the line that joins terminal entries with a newline and the line that assigns the two board results to separate variables.

Those two operations tell you what each caller can use.

Try the interfaces on paper without writing any of this chapter's ticket IDs. Sketch a list containing a single ID. If you gave the caller that ID as a bare string, what would a newline join do to its letters? Sketch a board with just one waiting row.

Where will the caller get the two values it needs to make a sentence about that row? Finally, cross out the last card. An empty project still has two columns with names. Draw the result you could hand back that would let Python unpack two values and find zero rows in each.

Close your previous solutions. In the two draft files keep the existing entry point and its project argument. Replace each draft title with the title for its reader, `Ready` for the terminal and `Board` for the board.

Implement the two functions yourself. Think about which layer already knows how to compute a dependency and which layer knows how to format an empty response. The view should work for the project its caller supplies on this invocation.

The recipient can run it in another directory, on another project, with different cards.

Review your drafts against the sheet before asking the workers to read them. Follow the empty project through each return statement. Then trace the two equal-priority rows without changing their order.

Finally, imagine a completed prerequisite. Its own ID must disappear from the display while its status remains available to decide whether another card is ready. If you chose to repeat that calculation inside a view, point to the line that will need to change in each implementation if the dependency rule changes.

If you use the supplied functions, point to the argument that selects the data and to the place where the two column results separate.

Back in `ch14/start`, run `python lab.py work`. The launcher uses the installation for the selected build. It opens the worker session against the bound project.

Enter the following lines at the workers prompt. The first two register the roles. Check their names with the third command before asking the assistant to queue the work.

```text
/tasks add cli
/tasks add board
/tasks
/tasks run parallel
```

Run `/agents`. Then use `/tasks select cli` or `/tasks select board`, followed by `/context` and `/diff`. Read the responsible file and check command in the context. Inspect the proposed text and current request number in the diff.

Check the title, function signature and returned values against your draft. Repeat the inspection for the other role. Starting parallel work lets the two candidates wait for review at once. You can still approve one while the other stays queued.

Before approving anything, add three details to the handoff note. Give the path you expect to change, the other path you expect to remain clean, and the action the selected request would authorize. A request to write a file and a request to test it have different effects even when both mention the same role.

If you spot the wrong proposal now, exit and begin a fresh practice run with corrected drafts. Changing a draft on disk cannot retroactively change the text you just inspected in a queued request. The revision command in the next section handles a candidate whose content check has failed.

## 14.3 Recover from a stop and repair the integrated program

Select the role you chose on your sheet. Inspect its current `/diff`, then enter `/approve`, a space and the request number shown there. Check that you approved a write.

Run `/tasks`, copy both rows with their phases and request numbers, and immediately enter `/exit`. Leave the working directories in place. You've stopped the installed assistant with one candidate on disk awaiting a test and the other still awaiting permission to write.

```figure id=14.2 src=recovery
Which evidence survives the stop? Match the written file, the pending test and the request you must inspect after restarting.
```

Work through Figure 14.2 while the assistant is closed. In each worker tree run `git diff`. The branch whose write you approved should show your change. The other should show no difference.

Beside `main`, open `workers.json` and find the `phase` under each role in `tasks`. Look in `worker-events.jsonl` for the actions leading up to the stop. The diff answers a question about file contents. The saved phase answers a question about outstanding work.

A diff by itself cannot tell the next operator that a test passed. If your sheet disagrees with the files, keep both observations while you locate the last recorded action.

Back in `ch14/start`, run `python lab.py work` again. At the prompt enter `/resume` and `/tasks`. Compare the roles, phases and request numbers with your note. Old numbers identify earlier proposals.

Use the current number for a new approval. The role already at the test phase needs a content check. The role at the write phase still needs a write followed by its own check. Select each role in turn, inspect its diff and phase, and approve only the action you meant to take.

Run `/tasks` again after an approval to find out what became eligible next.

If a role reaches `failed`, save the failing input and actual result. In that role's working directory run `python check.py cli` or `python check.py board` as appropriate. A disagreement in the returned rows raises an assertion containing the project, expected result and actual result. Look at the structure as well as the IDs.

Two correct lists inside a single list can still disagree with a caller expecting a pair. Fix the candidate in `drafts`, select the failed role in the worker session and enter `/tasks revise`. Inspect the new diff and approve the new write and check separately. Record a second write as a revision.

Explain why a corrected candidate needs another write. What would a second write of the original candidate accomplish?

Once both roles show `done`, exit. In the `cli` worktree run the first block below. In the `board` worktree run the second. Check the filename reported by each final command before moving on.

```sh
git add cli_view.py
git commit -m "Return ready tickets for the selected project"
git show --stat
```

```sh
git add board_view.py
git commit -m "Return both board columns for the selected project"
git show --stat
```

Open a terminal in the printed `main` path. Merge the two branches and inspect the history.

```sh
git merge --no-edit cli
git merge --no-edit board
git log --oneline -4
git status --short --branch
```

Unfold your predictions. Run the actual commands below in `main`. Each board command prints the path of a newly generated page.

Open that specific file before moving to the next project. A page left open in another tab retains its original contents.

```sh
python main.py ready Mobile
python main.py board Mobile
python main.py ready Ops
python main.py board Ops
python main.py ready Archive
python main.py board Archive
```

Read the project heading, the order of ready IDs and each waiting ID with its prerequisite. Circle the smallest input that disagrees with your paper. Write down the command, predicted rows and observed rows before searching for the cause.

Two green content checks on the branches told you that each function worked when called with a particular argument. Where does the real user command obtain that argument, and what does it pass to the function? Compare the project that works with one that fails.

A correct heading and two incorrect lists can come from the same invocation.

Follow the first failing call through `main.py`. Make one change that explains the difference and rerun the same failed command. If it now agrees, rerun all six commands, including the first project that already worked.

In the recorded qualification run, export before the repair rejected Ops. After the repair the Ops ready IDs were O3 then O1, with an empty Waiting column. Check your own results before using those observations as a comparison.

Keep the integration fix in its own commit in `main`. Run `git diff`, then `git add main.py` and `git commit -m "Route the requested project to its board"`. Check that `git status --porcelain` has no output.

Your note should identify one command that failed before the fix and passed afterward, and another that passed both times. Together they give the next operator a way to repeat the diagnosis and check that the repair preserved the first user's result.

## 14.4 Have a recipient change the input

Return to `ch14/start` and run `python lab.py export`. Export checks the clean project, exercises the terminal and board for each registered project and checks that both worker tasks finished. It copies the committed project sources into `delivered` and writes `delivery.json` with the build identity, wheel digest, source commit and digests of the handoff files.

Record the printed handoff path. A digest lets a recipient detect a change to the contents against the recorded value.

In your file manager make an empty directory outside the project. From the printed handoff directory copy four items into it, preserving the folders themselves and everything inside them. You need the `release` folder, the `delivered` folder, the `delivery.json` receipt and the recipient's `lab.py`.

Open a terminal in that new directory. Imagine you are the colleague who receives those four items. The author has closed the assistant and gone home.

Which question can you answer from the receipt, and which question requires you to run the program?

```figure id=14.3 src=delivery
Follow the delivery from the wheel and receipt to a fresh installation. Where can a recipient first test a different task file?
```

Follow Figure 14.3 with these three commands in the new directory.

```sh
python lab.py verify-release
python lab.py install
python lab.py handoff-check --target delivered
```

First record the source mode, build ID and wheel digest. Next record the Python path and the imported package location printed during installation. The installer works offline and gives the recipient a fresh environment.

If verification reports a changed file, compare the copied items with the author's handoff and copy the originals again. Editing the expected digest would erase the evidence that made the disagreement visible. The identity of the person who supplied the receipt still comes from your handoff arrangements.

The last command runs the installed assistant's check, copies the delivered project into a temporary directory and computes the expected rows from the supplied task data. It invokes the terminal command and reads the two lists from the generated HTML. A pretty board with the wrong ticket in Ready will fail.

A change to its colors needn't affect those lists at all. For each project record the returned IDs and waiting descriptions. The check prints a page path, so two recipients may see different paths even when they agree about every ticket.

Now open only `release/profiles/blind.json`. Before running anything else, choose one dependency. What must happen for the blocked card to move to Ready, and which card does it currently wait for?

In a different project, order the open cards by priority and break ties using the input order. For the empty project write the complete expected terminal response and draw both board columns. Keep this prediction outside the handoff.

Then run the changed-input check.

```sh
python lab.py handoff-check --target delivered --profile blind
```

The command puts the alternate input into its temporary project copy. Compare the set of projects first, then the identities, order and waiting descriptions within each project. In the recorded blind run Mobile had M2 ready and M3 waiting for M2. Ops had O2 then O1 ready, with O3 waiting for O2.

Archive still had two empty columns. Count how many ready cards there were on the original Ops board and on the new one. A check that only counted cards would have accepted the wrong ticket. Point to the ID that makes the stronger check meaningful.

If a prediction disagrees, keep it beside the actual result. Locate the disputed row in the raw file, read its own status and its prerequisite's status separately, then check the priority and row order. If you misread a field, mark it and work through a second project without consulting the output.

If the program is wrong, repair the original working project, commit the correction and prepare a fresh handoff. Preserve the earlier delivery for comparison. The frozen release is the recipient's evidence of what arrived.

For a closed-book attempt, have a partner give you the request, a command index and an empty place for a recipient. Working alone, write down your acceptance evidence first and start a fresh pair of worktrees. Deliver four items your partner can verify and reinstall.

Show the interrupted phases, the changed request numbers after recovery and the failing user command you repaired. Ask the recipient to predict the blind results and check both views. Record graduation when the build source is your own and these observations agree.

Label a successful reference run as a rehearsal.

Finally, make an independent copy of the delivered project and put a copy of the blind input there as `tasks.json`. Change the Mobile prerequisite's status to `done`, keeping Archive empty. Before running either view, write which card should leave Waiting, which should enter Ready and which completed ID should disappear.

Run the two Mobile commands and the two Archive commands in that copy. Give a partner only the changed input row and your predictions so they can repeat the change in a fresh copy. If you disagree, compare the raw files before comparing the output.

Leave the frozen release intact.

Return to the assistant workflow you drew in Chapter 1. Trace one ticket as the author and once as the recipient. At the proposed write, point to the diff you approved.

At the restart, point to the phase that told you what action remained. At delivery, give your colleague the command they can run on their own copy to decide whether to take the next ticket.
