## 1.1 Two tickets left today. Which one can you assign?

The Web team has two open tickets. Jo takes T5 to export a report on failed logins. You take T8 to change the message people see when the login button fails. The manager wants the new message to address the most common error in the report. What message would you write while Jo is still counting?

Both tickets appear on a list called today. The manager reads that list to see what work remains. A colleague looking for something to start right now needs a different list, called ready. Work out what belongs on each from the cards on the manager's desk.

| Project | ID | Title | Status | Must finish first |
|---|---|---|---|---|
| Web | T5 | Export report | open | None |
| Web | T8 | Login button | open | Web T5 |
| API | T8 | Login token | open | None |
| Web | T1 | Login timeout | done | None |

Cover the API row. Copy the unfinished Web tickets onto a slip of paper. Circle each ticket you could hand to someone who wants to start work. Keep the slip. Later you'll mark the report complete, open a board on your computer and find the ticket you left without a circle.

Suppose Jo looks over your shoulder and asks why the timeout ticket disappeared. Read across that row to its status. Now try the same explanation for the button ticket. Its status alone gives you only half the answer. Follow the last column back to the report and read the status on that row too.

You'll use two programs to investigate questions like Jo's. TaskFlow holds the tickets and produces the lists and board. Edualc helps you read, change and test the TaskFlow code. You'll write part of Edualc in a directory called ch01/start. Then you'll take it to a different directory and use it to repair a search.

A colleague might send just this message. “Why can't I assign the login button?” A **model** produces an answer from the messages it receives. It can suggest a file to read. A **tool** is an operation the program can carry out, such as opening a file on your computer and reading the tickets inside.

Suppose the model asks to read a file. The tool opens it and returns the text. That text can travel with the next request, so the model has something new to work with.

This sequence of requesting an action, carrying it out and bringing back the result is an **agent loop**. A fixed local script makes the requests in this chapter. You can practice offline and inspect the results on disk.

<!-- chapter-map -->
```figure id=1.1 src=loop
Follow one read around the loop. Which arrow carries the contents of the real file into the next request?
```
<!-- /chapter-map -->

Trace the read in Figure 1.1 with your finger. Stop before the tool returns. What can anyone say about the file at that point? They can name the file they asked for. To quote the line in your copy, they need the text that comes back.

Now a colleague reports that search still returns closed tickets. The model or script proposes a patch. You need the location of the proposed edit and enough of the old and new text to judge the change. Your decision to let a requested action proceed is **approval**. Declining the edit should keep that write from reaching the file.

Suppose you approve the edit. The tool writes the file and reports back. Running a test requires another decision from you. Pause between those two actions. Which question could you answer if the manager called right then?

| Question | Where to look |
|---|---|
| What should we inspect next? | The model's suggestion or the local script's request |
| May the assistant make this edit? | Your decision after inspecting the change |
| Did the file change? | The write result and the file you reopen |
| Does the new behavior meet the ticket? | Your prediction from the ticket and the result of a test |

## 1.2 Install Python and start the offline assistant

Open the local companion you extracted from the ZIP described in How to Use This Book. Find ch01. It contains two directories called start and end.

Open start in your file manager and locate lab.py. You'll run that file from a terminal, a window where you type commands and read the program's replies. Keep end available to check your own work later.

Find Python 3.12 under Downloads on the Python website. On Windows or macOS, follow the installer instructions for your system. On Linux, follow your distribution's instructions for installing Python 3.12. After installation, open a fresh terminal so it can pick up the interpreter you installed. The interpreter is the program that reads and runs Python code.

On macOS or Linux, check the version with the first command below. On Windows, open PowerShell and use the second command. Pick the one for your system.

```sh
python3.12 --version
```

```powershell
py -3.12 --version
```

Look for a version beginning with 3.12. The digits after 3.12 can differ. If another version appears, find the full path to the interpreter you just installed and use that to check again. In the remaining commands, replace python with the command you checked. For example, Windows readers who checked the version using the launcher should keep the version option with the launcher name.

Copy the location of ch01/start from your file manager. In the first line below, replace the sample path inside the quotation marks with that location. The command cd changes the directory where the terminal looks for files. The quotation marks keep a directory name containing spaces together. Run the three lines in order.

```sh
cd "path/to/ch01/start"
python lab.py check-start
python lab.py demo
```

The first lab command reports the Python version and the directory containing the exercise. Look for the end of that path and write it on your slip of paper. Leave space beside it for the target, the directory whose files the assistant will work on. On a fresh copy, the line about the target says Target: not prepared. You'll fill in that address in Section 1.4.

Suppose the first path ends in end and the target says it hasn't been prepared. Which should you deal with first? Return to start and check the path again. If you keep the wrong terminal open, you could edit the exercise in one directory and run a perfectly good copy in another. A passing test there would tell you little about the change you made.

If the interpreter reports that it can't open lab.py, find that file in your extracted companion. Compare its containing directory with the address you supplied to cd. Open the terminal there and try the first lab command again.

When the demo asks for a section, type 1.2 and press Enter. It uses the completed board code in a separate practice directory. Find the project name beside each list in the terminal. Then find the two Web lists and read the ID and title of each ticket aloud. Compare each pair with the tickets and circles on your slip.

Imagine that someone hands you a checklist that says only “two today, one ready.” Could it catch a program that puts the button ticket alone on ready? Put your finger over the one ready ID on the screen. Substitute the other Web ID in your head. The count stays the same. The person you send to work on the button would have to wait for Jo.

Predict the next handoff while you can still see the initial lists. Once Jo finishes T5, how many Web tickets can someone start? Record the ID alongside the count. Use the upper part of Figure 1.2 to check your starting point, then uncover the lower part to check your prediction.

```figure id=1.2 src=cards
Find T8 on the two Web lists before T5 is complete. Which list includes it? Which other card explains the difference?
```

## 1.3 Change one card and find out who can start

Uncover the API row on the manager's table. Both teams have a T8. One handles a button and the other handles a token.

Write two predictions. Which Web ticket moves out of Waiting when the report is complete? Where will the API token appear after that change? Back in start, run the completed example with one change to its input.

```sh
python lab.py try --finish Web:T5
```

Compare your terminal with this recorded run. The recording shortens the temporary directory prefix to `<temp>`. To open your own board, use the full path printed on your computer.

```output trace=cards.json
```

Open the printed HTML file from your file manager. Find Login button on the Web board, then return to the terminal and find Login token under API. What would a colleague learn if you sent just the message “T8 is ready”? Include the project and title so they can pick up the right job.

Cross the finished report off both Web lists on your slip. It disappeared because Jo finished the work. The button also disappeared from a column, but it disappeared from Waiting. Someone can now start it. Those two messages would send the next person in quite different directions.

```callout kind=pitfall
Still seeing T8 in Waiting? Compare the browser address with the path printed by this run. Close the old page, open the new file and check the project. Refreshing an earlier file shows the board from that earlier run.
```

### Find the row that changed between boards

Close the browser. From start, run the following commands. Before reading the second result, recall which card you told the program to change.

```sh
python lab.py demo 1.2
python lab.py try --finish Web:T5
```

The first path points to a board made with the initial cards. The second points to a board made after the report was finished. Open both containing directories.

Each holds tasks.json, main.py and a web page. Their names alone can't tell you which board shows the finished report. Open both copies of tasks.json and find Web T5. Read its status in each.

The files use JSON, a text format for storing data. Square brackets enclose a sequence of values. Here the outer pair holds the whole stack of cards. Each pair inside holds one card.

Read its values in order as project, ID, title, status, priority and the ID it depends on. A final value of null means the ticket is waiting for no other ticket.

Read the Web button card across in both files. Each value is the same, down to the ID in the last position. How did this ticket move columns without a single change to its row? Draw a line from the last value on the button card to the card that tells you whether the report is complete.

If you stored readiness on the button card itself, finishing the report would require another edit. You would have to find every card waiting for the report and mark it ready. Miss one, and a colleague could spend the morning waiting for work they could have started. TaskFlow stores completion on each card. It answers the readiness question when it reads the project to build the list.

### Ask TaskFlow directly

Keep the path to start on your slip and open a second terminal. Change to the directory containing the second tasks.json. If you copied the web page's path, take the file name off the end. That directory has its own main.py. Run the ticket program directly there.

```sh
python main.py ready Web
python main.py ready API
python main.py ready Docs
```

Put each answer under its project name. The first two have the same ID and different titles. Docs is a recognized project with no ready tickets.

Change the last argument from Docs to Doc and try again. If the manager wants to know whether the documentation team has work it can take, which reply gives you a list you can use? Which asks you to check the name?

An empty list and an unrecognized name need different follow-up questions. Before you count tickets, check that the program accepted the team you asked about. Even an accepted empty list answers only the question you asked about ready work. A team could still have tickets waiting on other people.

Open the second `Web-board.html` in your browser. Change the second terminal's directory to the folder containing the first board and ask for ready Web again. You can now show someone two apparently conflicting answers without editing a ticket.

Bring them into agreement by choosing the same directory on both sides. Close the second terminal. In the original terminal you still have start, where you'll write the function that chooses the assistant's target.

## 1.4 Send the assistant to the right directory

You start Edualc in the directory containing your assistant code. Where should Edualc look for search.py, the file you want it to repair? If it always opens the directory you started in, a file with the right name in a different project could send you down the wrong path. Give the assistant a small text file containing the address it should use.

In the system terminal, from start, prepare a copy of the search program. Record the target address beside the path on your slip. The command prints an absolute path. An absolute path starts at the root of the drive or file system, so it still names the same place if you change your working directory.

```sh
python lab.py prepare search
```

Open entry.py in start with a text editor. Find the function named select_target. Its input here is binding, the path to the small file containing the address. You need to open that file before you know which directory to return.

Read Listing 1.1 once and point to the two different paths. Which one could you open to read a line of text? Which one would you expect to contain a file called search.py? A line copied from a text file might end with a newline. Think about what that extra character would do if you kept it in a directory name.

```listing id=1.1 file=ch01/end/entry.py region=select_target
```

Keep the import at the top of your file and the line beginning with def. Replace the line beginning with raise inside your unfinished function with the body shown in Listing 1.1. Start by entering the line that reads the address. Save the file.

Read that line from the inside out. The read gives you text, strip removes surrounding whitespace and Path turns the remaining address into a path you can check.

Add the checks and the return, keeping the indentation shown. The slash between the target and the file name builds a path to the file inside that directory. Check both failure conditions. An address that depends on your current directory can lead you somewhere different tomorrow. An absolute address that leads to a directory without search.py also fails to identify a usable target.

Leave the editor open. From your original system terminal, test just the entry function. If the test fails, compare the editor's path with the directory in your terminal before you change the function again. Both should point to the same start exercise.

```sh
python lab.py test 1.4
```

When the test reports OK, launch the assistant from that same directory.

```sh
python -m edualc --learn
```

At the assistant prompt, enter `/status`. Compare its target with the address printed by prepare, one directory name at a time. Look at the mode as well. In script mode the requests come from the supplied script, and the files come from the current target.

To return to the system terminal, enter `/exit`. Use the same launch command from start to enter the assistant again.

### Read a request as three messages

Think of passing a note to the next person who needs to act. A Python dictionary lets you look up a value by a name called a key. In a message, role tells you who's speaking and content tells you what they said. Listing 1.2 is a sketch you can read on paper. Which entry asks someone to open a file?

```listing id=1.2 file=ch01/end/messages.py region=messages
```

Only task and reply have a role and content. The request names the tool and its argument. Give someone just the first note and ask them to quote the condition in the current search. They know what to look for, but they have yet to see the file.

The read request provides its name. The tool uses that name in the selected directory and sends back what it finds.

Cover the last note. What would a second request be missing? In a model conversation, including the reply gives the model the text to examine. Here the script reads and compares the local file directly.

The messages illustrate how a conversation could carry the result. If you switch directories, the name on the request can stay the same while the answer changes. Take a fresh reading before you approve an edit there.

## 1.5 Decline once, then approve the edit and the test

Your target search checks titles and returns completed tickets among the matches. Set two conditions for the repair. Exclude completed tickets whose titles match. Keep every open ticket whose title matches.

Returning an empty list would satisfy the first condition even if the team had a whole day's work waiting. Your second condition catches that mistake.

Open case.json in the target with your editor. Read the IDs, titles and statuses in tasks, covering the field called expected. Write down the IDs you would keep for the query login. Hold on to that prediction so you can compare it with the result the program returns.

At the assistant prompt, enter `/diff`. A diff shows the old line and its proposed replacement. Check the file name and find the condition that compares the query with the title. Which part of that comparison survives the edit? Read the added status check and explain both conditions to the colleague who will use the search.

```figure id=1.3 src=approval
Trace the steps from approving the edit. Where has the file changed while the test still needs to run?
```

Enter `/reject` the first time. Open search.py from the target you checked and reread the condition. Then enter `/propose` and inspect the new `/diff` before entering `/approve`.

Reload the file from disk in your editor. Find the words that changed between the two readings. At this point you can report that the edit reached the file. Keep the test result blank on your handoff sheet.

Enter `/verify` and inspect the command it proposes. The option -I starts Python in isolated mode, and -B keeps it from writing bytecode cache files. Enter `/approve-tests` to allow that command to run.

Compare the returned IDs with your prediction. A colleague asking whether you kept the open match can check that comparison. A record of your approval alone tells them only which action you allowed.

The recorded session below starts with a diff. Find the refusal that follows it. Find the second diff, the word untested and the first line that names an ID from the passing test. Point to the interval between the last two on Figure 1.3.

```output trace=repair.json
```

### Give the search a case it hasn't seen

The first repair kept T8. Someone proposes keeping only the first matching title. On the original three cards, this shortcut happens to pick the same ID.

Try two rules on paper. Under one, stop at the first matching title. Under the other, keep every open match. What would a test using just those three cards tell you about the shortcut?

Leave the practice files alone for this experiment. Make four paper tickets. For this paper test only, change the query to `Login` with a capital L. A correct search ignores letter case.

A is Login help and is done. B is Login button and is open.

C is Export report and is open. D is LOGIN token and is open.

Read the cards in order and write the IDs you expect before consulting the table.

| If the program returns | What to examine next |
|---|---|
| A alone | Does it return immediately at the first matching title? |
| B, C and D | Did it check status alone? |
| B alone | What happens to different letter cases or a second match? |
| B and D | Swap their input positions and check the order again. |

Getting only B leaves at least two possible explanations. Give D exactly the same title as B, leaving everything else alone. If D comes back, investigate letter case. If only one match comes back, check where the search stops. The second case gives you a way to distinguish two causes that produce the same first result.

You're doing this on paper because the chapter assistant accepts the search program and check script it prepared. When you write a check of your own, carry across all three pieces from the experiment. Save the input cards, the IDs you worked out in advance and the result you got when you ran the search.

### Keep your entry function

Enter `/exit`, close the terminal and open a fresh one. Change back to your original start directory. Reopen the target search.py, launch the assistant again and check `/status`.

You can reread the file on disk. Can you also bring back the conversation leading to the write? Imagine shutting down between the write and the test. Keep the question of what survives until Chapter 3.

Enter `/exit` again. At the system prompt run `python lab.py test all`. When it passes, save your own entry function for later assembly from that same start directory.

```sh
python lab.py save-part
```

Record the directory it prints. Under my-build/ch01 in the companion, the numbered revision holds entry.py and a manifest.json with its source, interface, file digest and test result. The digest identifies the saved contents. Saving another revision gives it a new number.

To try again separately, run `python lab.py clone-lab` in your original start. Change to the printed copy with cd. The copy includes your current code, mistakes included. For untouched starter code, extract a fresh companion elsewhere and keep the original for comparison. In the new start run `python lab.py prepare search` for a separate target before editing.

To keep work from the copy, test it there and run `python lab.py save-part`. Back in the original start, replace the quoted path below with the revision directory printed by the copy.

```sh
python lab.py import-part "path/to/copy/my-build/ch01/1"
```

Import only your own trusted code. The original exercise tests the imported entry.py again and saves a numbered revision under its own my-build/ch01. Your working start still contains the file you were editing there.

Add a comment beginning with # to your working entry.py and save it in your editor. Does the revision you recorded already contain that line? Run `python lab.py save-part` from start again.

Compare your working file with the first and latest saved revisions. If you imported a copy, check the revision in between as well. Tomorrow, if a new change fails, that comparison can tell you which copy still holds the earlier tested code.

### What can you show at handoff?

| Your colleague asks | You can show |
|---|---|
| Which project did you repair? | The target from `/status` and the tickets in that directory |
| Did the condition change? | The proposal from `/diff` and search.py reopened after approval |
| Did you keep the open matches? | Your prediction from case.json and the IDs returned by the separately approved test |

### Try it with the book closed

At the system prompt in start, run `python lab.py prepare independent` to collect another project. Put the steps away. Give a colleague the open matches for login. Identify the target and the IDs to remove and keep before allowing a write.

Decline once and record what happens to the file. Propose the edit again and keep the reviewed diff, test result and target address together.

Locate the moment after the write and before the test on Figure 1.3. Close the book and draw how the first file read returns to the conversation. Exercise 1.1 gives you the acceptance checks for this handoff. For Exercise 1.2 take a fresh target. What should happen to an earlier request if someone edits the file after you inspect it?

In Chapter 2 you'll put the project choice into a configuration file. You'll be able to point to the setting that selected the project when the assistant starts.
