## 10.1 Build /worktrees from Git output

“I changed the title to Ready.” You open cli_view.py and the title still says Draft. Before either of you edits it again, compare the full paths in your editors. Chapter 9 left you with three copies of that file. You can both be looking at the latest contents of a file with that name.

You will build a sidebar with one row per worktree. A **worktree snapshot** collects the directory, branch, commit and editing status of each worktree during one round of checks. Draw those four columns on paper. Suppose the cli and board branches point to the same commit. Which column would tell you that someone has started editing a file in cli?

On Windows, open both terminals in WSL before you start. Use Python, Git and a fresh copy of the companion inside that same Linux environment. If you created the practice repository in Windows, initialize a new pair in WSL. The saved paths belong to the environment that created them.

In a system terminal, open ch10/start in your extracted companion. Run the two commands below. The first prints the directory and Python version. The second creates a fresh practice repository and prints its worktree paths. Copy the full path after main, stopping before the commit ID.

```bash
python lab.py check-start
python lab.py init-repo --pair
```

Open another terminal and change to that main directory. Keep the first terminal in start for your Python work. In the second, run `git worktree list --porcelain`. Look for three lines that begin with worktree.

Each introduces a directory. The HEAD on the next line identifies the commit checked out there. A branch value such as refs/heads/cli gives you the short branch name cli.

Fill in the first three columns on paper. The main directory is the one whose path you copied. Three HEAD lines can all contain the same ID because each new branch began at the same commit. Read down the cli entry again. Where would you look for an edit that hasn't reached a commit yet?

```figure id=10.1 src=rows
Follow one directory from the worktree list to the status query. Which path connects the two results?
```

Follow Figure 10.1 in start/sidebar.py. Find the unfinished sample function. Ask Git for the same list and add the -z option. Git then puts a null character between fields.

Two adjacent null characters separate records. A directory can contain spaces, so keep the entire value after the first space in each field. Listing 10.1 shows where that value goes next.

```listing id=10.1 file=ch10/end/sidebar.py region=sample
```

Implement sample in your copy. For each path, run git status with the same porcelain and -z options. A successful command with empty output means clean. Any content means dirty.

This includes a new file Git hasn't been told to ignore. Store the branch, full HEAD and dirty flag together in a tuple. Use the full path as the dictionary key.

The supplied git helper passes the path to Git with -C. You can stay in main and ask separately about its neighbors. Try the following commands in terminal two. With a fresh pair, each returns you to the prompt without printing a filename.

```bash
git -C ../cli status --porcelain
git -C ../board status --porcelain
```

Suppose someone removes board while your function is gathering statuses. The helper reports a failed command by raising an exception. Let that exception reach the caller. Returning a dictionary of the two entries gathered so far would give the display a different message. It would look like a completed observation in which board had disappeared.

### Join two queries for one directory

Try just the first record before debugging a whole screen of rows. In the second terminal, still in main, start Python with `python`. Enter these lines at its prompt. Press Enter on an empty line after the loop. The repr function makes the otherwise invisible separators visible.

```python
import os, subprocess
raw = subprocess.check_output(["git", "worktree", "list", "--porcelain", "-z"])
record = os.fsdecode(raw).rstrip("\0").split("\0\0")[0]
print(repr(record))
for item in record.split("\0"):
    key, _, value = item.partition(" ")
    print(key, repr(value))

```

Pick the worktree field. The first space separates its name from its value. If a path ends in my project, the second space belongs to the directory name.

A field such as detached may have no space. Python still gives you a key and an empty value. Listing 10.1 uses detached as its branch label when the branch field is absent.

Look at the conversion before the split. Git sent bytes, and os.fsdecode reads them using your system's filename encoding. The helper makes the same conversion for status.

An empty byte string and an empty decoded string both count as false. Even a single newline counts as true. Check the returned value directly, before formatting it for display.

Exit Python with `exit()`. If you lose track of the second terminal's location, run `git rev-parse --show-toplevel`. Compare the result with the main path you saved.

Finally, swap the order of cli and board on paper. Your dictionary still associates each status with the directory where you queried it. If the screen ever marks the wrong row dirty, check the path passed to the second Git command.

## 10.2 Keep the conversation on the left and status on the right

Draw a terminal 90 columns wide. Reserve 34 columns on the right and leave 56 for the conversation. On the bottom line of the left side, write a prompt followed by ac. Put your pencil between the two letters. While you wait for a status update, you want to type b at exactly that spot.

There are two things the program must remember when it clears the screen. One is the text you haven't sent, called the draft. The other is the insertion position within it, called the cursor.

Figure 10.2 shows both. Cover the bottom row to hide the worktree status. Where should you insert b to turn ac into abc?

```figure id=10.2 src=split
Hide the status panel while a draft is open. Which two values let you resume editing in the same place?
```

Complete layout in start/sidebar.py. Its arguments are the terminal width and a flag saying whether you want the sidebar visible. When the flag is true and the terminal has at least 80 columns, reserve 34 for status. Return the width available for the conversation. Otherwise give the conversation the full width.

Next, complete labels. Read one stored row at a time. Include the directory's last component, short branch name, first seven characters of the commit ID and the word clean or dirty.

End with the number for the current worktree at that path. You will assign that number in the next section. Keep the full commit ID in the snapshot for later comparisons.

```listing id=10.2 file=ch10/end/sidebar.py region=layout
```

Compare the jobs in Listing 10.2. Layout returns one integer even when there are three worktrees. Labels yields one string for each row even when the window is too narrow to show the sidebar. That lets the /worktrees command print the same labels in the conversation. Changing where the labels appear requires no further Git query.

The companion provides the editing loop in screen.py. The program uses curses, a terminal library available on macOS and Linux. 

The loop keeps draft and cursor in memory. It reads them every time it draws the bottom line. The code reading Git can hand over fresh data without getting access to either value.

You will start the screen once you have completed the function that accepts fresh observations in Section 10.3. Here is the input test to use then. At the assistant prompt, send /sidebar on. Type ac and press the left arrow once.

Pause with the message unsent while the right side refreshes. Type b. You should see abc. Press Enter and check the conversation for the word you sent.

Send /sidebar off, then /worktrees. Locate the same cli row on the left. Turn the sidebar on again and narrow the window below 80 columns. Try /worktrees at that width. Widen the window and check that you can return to editing while the right side displays the status again.

### Redraw the screen and keep the draft

Think of cursor as the number of characters to the left of the insertion point. It starts at zero. After you type ac, the number is two.

A left arrow reduces it to one. The slices on the two sides of cursor now contain a and c. You could receive three status updates and still have the same two slices.

Type b and the left slice becomes ab. The new insertion position is two and the right slice still contains c. Before sending, press Backspace. That removes the last character in the left slice and restores ac.

If the letters stay intact yet new input lands after c, investigate the cursor position separately from the draft contents. Use plain English letters for this test. Some characters need more screen columns than others, which this small editor does not calculate.

The prompt occupies two columns, so position zero in the draft appears in the third column on screen. Try an English sentence longer than the visible input line. Use the arrow keys to move back toward its start, then forward to its end.

Send it and widen the window enough to read the line. The editor moves the start of the visible slice to follow your cursor. Removing those hidden characters from draft would shorten the message it sends.

Check the width boundary before launching the screen. In terminal one, in start, run `python` and enter these two lines. Predict the three widths before evaluating the second line.

```python
from sidebar import layout
print([layout(width, True) for width in (79, 80, 81)])
```

At 79 columns you get all 79. At 80 the conversation gets 46, and the extra column at 81 takes it to 47. A mismatch only at 80 suggests a strict greater-than comparison where equality should also count.

Try the same widths with False. Each should now be available in full. Leave the interpreter with `exit()` before continuing.

## 10.3 Keep an older result from replacing a newer one

A **refresh sequence** gives each query a number when it starts. Suppose a query starts before you save an edit and another starts afterward. The later query can bring back the dirty row first. If the earlier result arrives next, which one should set the label? Numbering results on arrival would lose the information you need to answer.

In the editor, open ../cli/cli_view.py relative to the practice main directory. Change TITLE from Draft to Ready and save. Leave the change uncommitted. From main in terminal two, run `git -C ../cli status --porcelain`.

Locate the changed filename. Make a prediction for board before checking its status separately. You will use these two trees to check which directory each screen row describes.

```figure id=10.3 src=order
Query 2 returns before query 1. After accepting the dirty row, what should the display do with the late result?
```

In Figure 10.3, each observation could have been accurate when made. Your receiver has to choose which one can change the screen now. The worker running the Git commands puts a sequence number, result and time into a queue. The interface takes waiting results from that queue before it draws and reads another key. Only the interface needs to decide where the cursor belongs.

Open State.accept in sidebar.py. Compare the incoming sequence with the largest one already handled. Return immediately for an equal or smaller number.

For a larger number, update self.seq before handling the result. A result of None means this round failed. Mark the state stale, keeping the existing rows and the time of the last successful observation.

An empty dictionary means the query succeeded and reported zero rows. Test for None explicitly. A truth test would put an empty dictionary and a failed observation into the same branch. On the screen STALE next to a time tells you when the displayed rows were last observed successfully. A more recent failed query cannot tell you what is in the directories now.

Use Listing 10.3 to complete the method, including the lines that assign numbers to newly seen paths. Section 10.4 will test those lines with two worktrees that use the same directory in turn. Save the file. From terminal one in start, run the probe, then start the chat.

```listing id=10.3 file=ch10/end/sidebar.py region=reconcile
```

```bash
python lab.py probe delayed
python lab.py chat
```

The probe deliberately delivers dirty observation 2 before clean observation 1. Its report identifies the accepted number and the dirty flag. The interactive worker queries one round at a time. The probe lets you check the receiving code under a particular delivery order without trying to slow down your disk.

Try the cursor and width checks from Section 10.2. Leave the assistant running. In terminal two, change the cli title again and save. Look for dirty beside cli while main and board keep their previous status.

Restore Ready, then change the body of view to `return ready(project)`. Keep the supplied import. From main run `git -C ../cli diff` and check that you recognize every change.

In terminal two, use the following Chapter 9 checks and commit only after both tests pass. Examine the staged difference before committing. Return to main afterward so you can remove a clean practice worktree from outside its directory.

```bash
cd ../cli
python check.py cli --wiring
python check.py cli
git add cli_view.py
git diff --cached
git commit -m "List ready tasks by project"
cd ../main
```

Look for clean and the new short commit ID beside cli. Two clean snapshots could have an edit and commit between them. If the first time you looked was after the commit, the new HEAD tells you more than the unchanged word clean.

### Work through a failed refresh

Give yourself four boxes on paper for the highest sequence, last success time, rows and stale flag. Observation 5 succeeded at nine o'clock with a single cli row. Observation 7 failed one minute later.

Fill in all four boxes. Now observation 6 arrives at two minutes past nine with an empty dictionary. Decide which boxes it can change.

After the failure you have sequence 7, the original time, the cli row and a true stale flag. The late observation leaves all four values intact. If you update the sequence only on success, observation 6 gets through and erases the warning. A later success with sequence 8 should advance the success time and clear the warning even if it contains exactly the original cli row.

Keep the chat open. In a third terminal, open Python in start and give the receiver the following inputs. The times are labels for this experiment. Look at both printed lines before trying a different order.

```python
from sidebar import State
st = State()
rows = {"cli": ("cli", "abcd", False)}
st.accept(5, rows, "09:00")
st.accept(7, None, "09:01")
print(st.seq, st.success, list(st.rows), st.stale)
st.accept(6, {}, "09:02")
print(st.seq, st.success, list(st.rows), st.stale)
```

Change the last call's sequence from 6 to 8 and repeat the final print. This time the receiver accepts an observed empty list. Inspect st.history for the removal.

If a removal appeared at sequence 7, check whether you supplied None there and whether your failure branch returned before comparing paths. Exit this interpreter with `exit()`. Keep the two original terminals open.

## 10.4 Implement /worktrees history

A **worktree instance** is one worktree during its lifetime at a particular path. Yesterday a reviewer approved a title change for cli. Today you find a cli directory with the same branch and commit. Could someone have taken the first worktree away and put a fresh one there? You will test that possibility while keeping the assistant open to observe the change.

Send /worktrees history in the assistant. The first entry says earlier history unknown. Look for the first observation of each directory and the change of HEAD after your commit. This history starts when you open this chat. A removed directory loses its current sidebar row and can still have an entry in the history.

```figure id=10.4 src=instance
The directory returns with the same name. Which observation separates the old request from the worktree now at that path?
```

Follow Figure 10.4 through Listing 10.3. Subtract the new snapshot's paths from the previous paths. Each path left over has disappeared. Record removed with the last known commit and delete its instance number.

When a new path appears, assign it the current sequence number and record observed. Two paths first seen together share that number. Identify a worktree by its path and instance number together.

A path present in both snapshots keeps its number. Record head if its commit changes. An uncommitted edit can turn its label dirty without adding a commit to the history. If your own commit is missing, check when you started the assistant and which HEAD it first observed. Its history can only compare successful observations it has received.

In terminal two, verify that you are in main and run `git -C ../cli status --porcelain`. It should print nothing. In the assistant, enter /propose cli, then /diff.

The proposal changes the title in cli_view.py to Reviewed. Copy its request number, path, instance number, full HEAD and file digest. A digest is a value calculated from the file's contents that you can compare before writing.

Keep this request pending and leave the chat open. Closing it discards its pending records. In terminal two, from the practice main directory, run the following single command.

```bash
git worktree remove ../cli
```

Wait until the cli row disappears. In the assistant, send /worktrees history and find the removed event for this path. The branch still exists. Once you see the removal, return to main in terminal two and check out the existing branch at the old path.

```bash
git worktree add ../cli cli
```

Wait for cli to appear again. Send /propose cli and /diff in the assistant. Compare the two requests. The path, commit and file digest match. The instance numbers differ.

Type /approve, a space and the **first** request number, then press Enter. Send /trace to read the refusal. From main, verify with `git -C ../cli status --porcelain` that no file changed. Leave the second request pending and keep the chat open.

Pause external edits during approval in this single-user exercise. Also consider what happens if you perform both Git commands between observations. With the same path present in both snapshots, the receiver has no evidence that the original worktree went away. A new instance number depends on the receiver seeing that absence.

### Diagnose a refusal from the evidence

Draw two columns for the original request and the new observation. Find the full directory path and the instance for that path before comparing the commits and file digests. A sidebar row uses a shortened commit ID.

Read /diff in a wide window to inspect the full request. Point to the first field that differs. It tells a colleague more about this refusal than the request number alone.

If Git reports changes when you try to remove cli, keep the worktree. From main run `git -C ../cli status --short` and `git -C ../cli diff`. Finish the Chapter 9 tests and commit the intended edits in cli.

Check any unfamiliar file separately and preserve work you need. Make a fresh proposal once cli is clean. Otherwise the new commit alone could explain a later refusal.

If the recreated path keeps its instance number, look for removed in the history. The commands may have run too close together, or a failed refresh may have left old rows on screen. Watch the last success time.

Begin again with a clean cli and a fresh pending request. Wait for the corresponding removal event before recreating the directory. Leave any missed change in the first attempt marked unknown.

Git may report that the branch is already checked out elsewhere. In main, run `git worktree list` to locate it. Keep that directory intact. Enter `/quit` in the assistant and run the pair initialization again in start to create a separate practice repository. Use the newly printed main path in terminal two and reopen the chat for that pair.

For a different refusal, keep the same worktree throughout. Propose a title change, then add a comment above the function in cli_view.py. Leave it uncommitted. Which three of the four recorded values will stay the same?

Wait for dirty. Try approving the pending request and check the file difference. Your comment should survive and the title should retain its previous value. Compare the digest with a fresh proposal for the edited file.

The trace gives the same general refusal in both experiments. Give a colleague the worktree history and the file difference from each attempt. Ask them to identify the removal in one and the surviving edit in the other. Check their explanation against the instance numbers and file digests. You can leave the comment in its exercise directory and start a fresh pair for another attempt.

The recorded run below tests the late clean row and a path that disappears between successful observations. Read the accepted frame number on the first line. Compare the two instance numbers on the second.

```output trace=frames.json
```

### Close the book and find the edited tree

In terminal one, enter `/quit` to leave the chat. From start, run `python lab.py test all`. After it passes, run `python lab.py save-part` to keep your sidebar.py. Create a fresh practice pair and change one title. Shrink the terminal until the sidebar disappears.

Using only assistant commands, name the tree with the edit. Widen the terminal and compare the row with Git's output. Hand over the directory, the status and the draft characters you preserved across a refresh.

For a second check, deliver a successful snapshot followed by a failed observation. Compare the last success time, stale flag and history length. A removal event here would cause the original path to acquire a fresh instance when sampling recovered. Trace the supposed removal back to the evidence that produced it.

In Chapter 11 you will give work to two assistants. A path and instance show where each one works. You still need a way to tell whose assignment belongs there.
