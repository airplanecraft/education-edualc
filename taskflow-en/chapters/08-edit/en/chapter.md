## 8.1 Find the line to change with three task cards

“I searched for login. Why is yesterday's completed task back?” Open `ch08/start/taskflow/tasks.json` in the companion code. Copy the ID, title, and status of each record onto a separate card.

Keep the cards in file order. Cover the status column and circle every title containing the search word. How many of those circles can you erase without looking under the cover?

Uncover the cards. The first circled task is complete. The second still needs attention.

The person who filed the ticket wants the ID of the second card. They might search again tomorrow after somebody changes a status. Your change has to work with whatever cards the program receives that day.

Make three copies of the entire ch08/start folder beside the original. Name them hand, once, and session. Each should contain edualc, taskflow, and lab.py directly inside it.

You will make the same repair by hand, through a single command, and in an interactive session. Start at the root of the companion code. These commands use Python 3.12. On Windows you can use the py -3.12 command you set up earlier.

```sh
cd ch08/hand
python -B lab.py demo
```

Find the output line labeled called. It tells you which search.py supplied the function. Open taskflow/search.py in the hand copy. The legacy directory contains another file with the same name. If you edit that one, the demo will keep running the original condition even after you save.

Follow the indentation down the function. Each call starts with an empty list named matches. Each trip around the loop puts one entire record in task.

The if line decides whether the more deeply indented append call runs. That call copies the full ID into the list. After the loop finishes, the function returns the list in the order it built it.

Try LOGIN as the query. Calling lower on that string gives login. The function also lowers the title before looking for the sequence of letters.

The first card passes because login occurs within login timeout. Now read its status aloud. Would you include its ID if both the title check and the status check had to pass? Answer the same two questions for the second card before reading Figure 8.1.

```figure id=8.1 src=patch
Follow the cards in input order. Which check stops the last card?
```

In your hand copy, find the entire line beginning with if query.lower(). Replace it with the line below. Keep the leading spaces and the colon at the end. Leave append one indentation level deeper.

```python
        if query.lower() in task["title"].lower() and task["status"] == "open":
```

Save and run the demo again from hand. If Python reports an indentation error, compare the two lines around append. If it reports a missing key, check the spelling inside the quotes against the input record. If both login IDs still appear, compare the called path with the file you just saved.

Run these queries from the same terminal. Each starts a fresh Python process and reads the version on disk.

```sh
python -B lab.py query LOGIN
python -B lab.py query export
```

The export card comes last in the file and first among the cards matching export. Imagine a repair that simply discards the first matching ID every time. It passes your original login example.

For export it loses the only card the caller wanted. Keep both queries when you show someone the repair. Together they tell you something that running login twice cannot.

Try explaining the bug to the person who filed the ticket. Use the titles to show that the query found what it was asked to find. Then point to the status that makes one of those matches unsuitable for the list. That distinction matters when you review a proposed change to title matching.

For example, a proposal could insist on exact equality between the title and the query. Compare login with the full title Login button after lowering both strings. The two strings differ in length. That proposal would hide the completed card at the cost of hiding the open card too.

## 8.2 Turn a proposed edit into a readable comparison

When you edited the condition by hand, you picked a file, found the old line, and typed its replacement. An assistant needs a way to specify the same edit precisely. Imagine proofreading a page with someone who asks you to change Wednesday to Thursday. If Wednesday appears twice, you need a few neighboring words to tell which occurrence they mean. A program has only the characters you give it.

Open the Python interpreter in hand with python -B. Try finding a few pieces of text before you use a whole source file. Enter the following lines at the Python prompt. The last line returns you to the shell.

```python
text = "one open task"
print(text.find("open"))
print(text.find("OPEN"))
print("aaaa".find("aaa", 1))
exit()
```

Count the characters before the o in open. The first result gives its position, counting from zero. The second search uses different capital letters and returns minus one.

In the third search, the starting position skips the first a. There are still three consecutive letters available. Two possible starting positions can overlap even when there isn't room for two separate copies.

Suppose you tell the program to replace the first occurrence whenever several qualify. Moving one paragraph above another could then change which paragraph receives your edit. A missing fragment calls for another look at the current file. An ambiguous fragment calls for enough surrounding text to distinguish the intended location.

A **source patch** specifies the old fragment and the text that should replace it. Every character outside the selected fragment stays in place, including a newline at the end of the file. Compare the starting edualc/edit.py with Listing 8.1 from the completed version. Old and new hold the two exact fragments. Before holds the whole file that contained the old fragment.

```listing id=8.1 file=ch08/end/edualc/edit.py region=preview
```

Follow the update branch with a finger. The first find locates a possible start. The second starts one character later, so it can spot the overlap you tried in the interpreter.

Only a single match reaches replace. An empty old string could fit between any pair of characters. The editor declines that request. It also declines a replacement that leaves the file identical.

Look back at the first assignment in preview. It clears the previous pending proposal before reading the file. Imagine proposing one valid change, then another that fails because its fragment occurs twice. Without that first assignment, approval could write the first change just after the editor complained about the second.

You need a different view when reviewing the result. A **diff** shows the lines that differ between two versions alongside nearby lines that help you locate the change. Python's standard library can make one from two strings. Open Python again and try this small example. Each backslash followed by n represents a line ending inside a string.

```python
from difflib import unified_diff
before = "name = 'login'\nkeep = True\n"
after = "name = 'login'\nkeep = False\n"
lines = unified_diff(before.splitlines(True), after.splitlines(True),
                     fromfile="before/example.py", tofile="after/example.py")
print("".join(lines))
exit()
```

Read the two file labels first. Three minus signs introduce the old label. Three plus signs introduce the new one.

The numbers between pairs of at signs locate the block in those versions. Farther down, a single minus marks an old line and a single plus marks a proposed line. A leading space marks a line shared by both versions.

Find the assignment to name. It gives you a neighboring line to recognize when you open the file. Keep the marks in the display when you review it.

Leave them out of any Python you type. Figure 8.2 follows the old fragment through both steps. Which step would fail if the old fragment appeared twice? Which step could you perform with just two strings and no file on disk?

```figure id=8.2 src=diff
A unique old fragment gives the editor one replacement to display.
```

Try describing the change without looking at the file labels. The plus and minus lines tell you which assignment differs. They cannot establish which directory contains the file that will eventually receive the assignment. Check both the registered path and the displayed lines when you return to the exercise copies.

## 8.3 Why read the file again at approval?

Move from hand to the untouched once copy. Run the demo and find the completed card in its matches. Then ask for a repair. The quotes keep the whole goal together as one shell argument.

```sh
cd ../once
python -B lab.py demo
python -B -m edualc fix "Keep only open matches in input order"
```

A local script supplies the proposed line in this offline exercise. Read the filename and the removed condition. Find the status check in the added line.

Answer no the first time. Open search.py and check that its condition still tests only the title. Run fix again, review the fresh proposal, and answer yes. When the command exits, run the demo again and look for the open card's ID.

Suppose a colleague adds a note to the file while you read the comparison. Writing the whole proposed text now would erase that note. The **base version** is the complete content the editor read when preparing this proposal. At approval it reads the file again and compares every character with that version.

The colleague could change a word to another of the same length. The path, file size, and line you planned to replace could all stay the same. In Figure 8.3, picture C as the same search function with one extra comment. Which version should your colleague find on disk after you approve?

```figure id=8.3 src=base
Both paths begin with approval. Only one still has the expected text.
```

Listing 8.2 follows the local action after approval. The editor takes the operation and both texts out of pending, then clears pending immediately. Pressing approve a second time after a failed check cannot retry the stale proposal.

Follow the update branch first. It writes a temporary file in the same directory, closes it, and replaces the registered name. The finally block cleans up a leftover temporary file.

This exercise assumes one writer at a time. There is still an interval between rereading the file and replacing it. The check can detect a change already present when it reads.

```listing id=8.2 file=ch08/end/edualc/edit.py region=apply
```

**Undo** restores the text from before a particular update. The editor retains a pair of texts in the running process. Call the original A and the approved replacement B.

If the disk still holds B, the editor can propose restoring A. The fix command has already exited. Start another session in once to see what it remembers.

```sh
python -B -m edualc --learn
```

Enter /undo at the assistant prompt. It should report that this session has no update to undo. Reopen search.py in once and check the approved condition.

A saved file survives the process that wrote it. The earlier text held in that process does not. Use the previous chapter's exit command to leave the assistant.

Move into the third copy, session. Run the demo to check that both login tasks still appear. Enter the shell commands first and the following four inputs at the assistant prompt. Keep that assistant running.

```sh
cd ../session
python -B lab.py demo
python -B -m edualc --learn
```

```text
Keep only open matches in input order
/diff
/approve
/undo
```

Pause after /undo displays the second comparison. Find the status condition you approved. It has moved to the minus side.

Reopen search.py from disk and look for that condition. It is still there while you review the proposed restoration. Enter /approve at the same prompt, then reopen the file. The shorter condition should now be back.

In Listing 8.3, follow the arguments to stage. The editor uses the same staging method with the texts in reverse order. Which text will the approval check expect to read?

```listing id=8.3 file=ch08/end/edualc/edit.py region=undo
```

Figure 8.4 shows two occasions to check for B. The first read happens when you ask for an undo. The second happens when you approve the reverse comparison. A colleague can save a change while you read that comparison, just as they could during the forward edit.

```figure id=8.4 src=undo
Find the approval that clears the record of the last update.
```

The recording below calls the same handlers as the menu. Each result check starts the demo in a fresh Python process so a previously imported function cannot supply the answer. Read only the three matches lines first.

Between which two did the repair reach disk? Where did the original behavior return? Then compare the direction of the two edits.

```output trace=repair.json
```

In your still-running session, propose the same goal again and approve it. Reopen the file in your editor. Add a final line containing `# reader edit` and save.

Enter /undo in the assistant. It should report that the file changed and stop. Reopen the saved file and find both the status condition and your comment. Keeping both is the evidence you want in this experiment.

### 8.3.1 Create a file before requesting an update

Enter /report at the session prompt. Read the absolute path and check that it ends at work/report.py inside your exercise copy. The menu prepares the work directory.

Open it in your file manager. If report.py already exists, use a fresh exercise copy and keep the existing file for comparison. Begin with an empty work directory.

```text
Create report.py printing T2
/diff
/approve
```

The base for this creation is an absent file. An existing empty file occupies a name in the directory even though it contains no text. The display shows one added print line. After approval, open the new file and read the ID inside its quotes.

Repeat exactly the same creation request. Read the refusal and check the file again. In Listing 8.2, the x mode asks the system for exclusive creation. An existing name makes creation fail. The b selects binary writing, so the editor encodes the text as UTF-8 first.

Try changing the program to print T3. Enter these two lines in the same session.

```text
/update
/permissions
```

The update request stops. You registered the filename and enabled creation proposals there. The permissions display tells you how to enable update proposals too. Confirm that the saved print call still contains T2. Then enter the following lines one at a time.

```text
/permissions update
/update
/diff
/approve
```

Pause after the first line. You have changed which operation the editor may propose for this registered file. The next line prepares a specific replacement. Open the file before approval to see which ID remains. If you reject this proposal, you will need to request another update before approving one.

The recording starts in an empty directory. Find the two refusals. One follows an attempt to create a second file under the same name. The other follows a request to update a file registered for creation alone. Which command makes the later update proposal possible?

```output trace=collision.json
```

Cover the approval row in Figure 8.5. You can still tell which file the assistant may touch and what kind of proposal it can make. You need the last row to connect one reviewed change with one write. Match that row to the actual pair of print calls in the recording.

```figure id=8.5 src=cheat-sheet
Check the location, permitted operation, and specific change before writing.
```

### A live suggestion with a plausible condition

Keep the offline session open. In another terminal, use a fresh copy of ch08/end beside your exercise copies. For a paid run, set up .env in that copy of ch08/end as in Chapter 2. Start learning mode there. You can also inspect the recorded condition below offline.

```sh
python -m edualc --learn --live
```

Enter the following inputs one at a time. The first shows the complete request before sending it. Answer yes only after checking that it contains the exercise source and your intended request. The next input displays the proposal. The last discards it.

```text
/suggest Keep only open matches in input order. Keep all task IDs and the marker comment.
/diff
/reject
```

The suggest command reaches suggest.py. The reply function receives the target, its existing source, and your goal. It must return complete source for review. The assistant gives preview the entire old file as the fragment to replace. You can inspect the returned Python on paper before deciding whether to approve a change.

In a live run, deepseek-flash returned the following condition for including a task.

```python
if not task.get("done", False) and query.lower() in task["title"].lower():
```

Pick up T1 and look for a dictionary key named done. The word appears as a status value, but the record has no key by that name. The second argument to get supplies a default when the key is missing.

T1 gets False, which the expression reverses to True. T2 gets the same answer. Both titles contain login, so the proposed condition admits both cards.

Look back at the request you inspected before sending. It included a function that reads title. It never showed the model a record from tasks.json. Write one sentence you could add that gives a concrete input and its expected ID. Could a reader derive the right field name from that sentence alone?

### Which action changes your decision?

Return to the offline session and open work/report.py. Suppose you have already changed T2 to T3 and a colleague now asks you to reverse that update. Enter /undo. Look at the two lines of the comparison, then reopen the file from disk. Which ID does it still contain?

Enter /reject and look again. The proposal you rejected would have changed T3 back to T2. Rejecting a restoration leaves the approved T3 on disk.

Enter /undo again in the same process. The pair of saved texts still lets you review that restoration. Decide whether to approve it after checking the two versions.

Draw three columns on paper. In the first, write the saved file. In the second, write any proposal waiting for approval.

In the third, write the text from before the last update. Change only the relevant entries after each command. Which entry survives rejecting the restoration? Which record disappears after you approve it?

Try the same drawing for a creation. Before creation there was no directory entry for the name. Clearing a new file would leave an empty file visible in the directory. This editor keeps text for reversing an update. It has no operation that deletes a newly created file.

## 8.4 Rearrange the cards to test a lucky answer

Return to the hand copy you repaired manually. You can leave the session running and open another terminal at ch08/hand. Start python -B and paste the following example into the interpreter.

The open tasks sit on opposite sides of a completed task. Their titles differ only in letter case. The larger numeric ID comes first.

```python
from taskflow.search import search
tasks = [
    {"id": "T90", "title": "Login", "status": "open"},
    {"id": "T6", "title": "Login", "status": "done"},
    {"id": "T40", "title": "LOGIN", "status": "open"},
]
print(search(tasks, "login"))
```

Circle the two surviving cards on paper. Copy their full IDs from left to right and compare them with the returned list. Suppose an implementation drops the first match.

Which of your circles would disappear? Suppose it sorts the results before returning. Which card would arrive first?

Look at the final character of each ID. A function that cuts off the last character loses information from both open tasks. A case-sensitive title check can change which cards qualify at all. This small input separates those mistakes because each would leave a different mark on your paper answer.

```python
print(search(list(reversed(tasks)), "LOGIN"))
print(search(tasks, "export"))
exit()
```

Reversing the input moves T40 to the front. The result should follow that change without modifying the original records or their IDs. In the second query, none of these titles contains export.

Expect an empty list. Compare this with the export query in section 8.1. The same word produced one match there because the input included a different card.

Keep a copy of both the query and the records beside any result you report. Imagine seeing just the empty list in a bug report. You could not tell whether an export card had disappeared until you knew which collection the caller searched. Here the hand-built collection contains no Export report record.

Close the completed edit.py and reconstruct the conflict check on paper. Write down the text the assistant first read, the text it hopes to write, and the text present when the user approves. Put your own comment in the third version. Underline what you would lose if the assistant approved the change using its first read alone.

Repeat the experiment in a fresh session copy. Request the repair and pause before approval. Add a comment to the end of search.py in another editor, save it, and then approve the waiting proposal.

Reopen the file and look for the original short condition and your added comment. Previously you introduced a conflict after the update and before undo. Here the first update has yet to reach disk.

Write down when you expect the comparison to be valid in each experiment. Before an update, compare against the file you started with. Before an undo, compare against the file you previously approved. A handwritten note at the end changes either comparison even if the line containing the condition remains identical.

If the experiment seems to succeed despite your added note, read back the full path in the assistant and the full path in the editor. A note in hand cannot affect an approval in session. Also check that you saved the note before approving the proposal. An unsaved editor buffer never became part of the disk version.

The first exercise asks you to repair, undo, and repair again in a single session. The second asks you to make a preview stale yourself. Gather evidence from your own copies, then run the supplied solution checks from the code package root.

```sh
python -B -m unittest discover -s tests -p test_ch08_solutions.py
```

Keep the three directories. Hand contains your manual repair. Once contains the result of a single approved command.

Session may still contain your comment and work/report.py. If you close the assistant, a new session needs its own update permission. In the next chapter an independent check will inspect the order you just verified with paper cards.
