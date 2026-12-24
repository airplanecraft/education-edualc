## 1.1 Why is yesterday's closed task back on today's list?

You closed the login timeout task yesterday. Today you search TaskFlow for login, and there it is again. Before you open the program, sort the cards yourself. Which IDs would you hand to the colleague working on open login issues today?

| ID | Title | Status |
|---|---|---|
| T1 | Login timeout | done |
| T2 | Login button | open |
| T3 | Export report | open |

Cover the status column. Two titles contain the letters you typed, even though both titles start with a capital letter. Uncover the column and write down the IDs you would keep. Save that slip of paper. In a minute you can put it beside the list your computer produces.

Here is the agreement between you and the person receiving the list. Find the keyword anywhere in the title, ignoring differences between upper and lower case. Keep every matching task that still needs work. List its ID in the order the cards arrived. If none qualify, leave the list empty.

You could paste these cards into a chat window and ask someone to sort them. But suppose you send only the complaint about yesterday's task. Perhaps yesterday's change never reached the file. Perhaps today's program read the change and then ignored it.

Both explanations fit the complaint. How could anyone choose between them from that sentence alone?

A **large language model** generates a response from the text it receives. It can also suggest what to do next. Consider this question from a recorded conversation with deepseek-flash: “T1 Login timeout is done. T2 Login button is open. Both match login. Why?” The response included “the search matches on shared keywords/tags, not on task status”.

This redacted exchange took place on December 22, 2026. The service counted 34 input tokens and 42 output tokens. A token is a unit the service uses to measure text. Only the task description went into this exchange. Look back at the cards and try to find the tags the response mentions.

The suggestion gives you somewhere to look. You could ask which fields the search reads. To settle that question, someone with access to your copy needs to open the file containing the search. A **coding agent** lets a model ask a program to carry out an action. A **tool** is one such operation the program makes available.

Follow the name of a file around Figure 1.1. The model can supply the name when it requests a read. A local program opens that file and sends back its text. At which point does someone need access to your disk? Which participant can now answer a question about a line in your copy?

<!-- chapter-map -->
```figure id=1.1 src=loop
Which arrow carries the filename, and which carries the code?
```
<!-- /chapter-map -->

For the first four chapters you will go from asking questions to handling tool requests. DeepSeek supports both, so you can keep the same account and conversation format as you go. When you prepare for Chapter 2, check availability where you live, tool support for your model and the prices then in effect. [Getting started](https://api-docs.deepseek.com/) · [Tool calls](https://api-docs.deepseek.com/guides/tool_calls/) · [Models and pricing](https://api-docs.deepseek.com/quick_start/pricing)

Today you can rehearse the entire read on your own computer. A **stand-in model** supplies a request written in advance, like an actor reading a line from a script. The local program still opens the file. If you change what the reader finds there, the text it returns can change even though the request stays fixed.

An actor can improvise. This script knows only its prepared situation. Save your own follow-up question for the live model in Chapter 2. You can reproduce the search problem today without an account, an API key or a paid call.

## 1.2 Search for login on your computer

Open a terminal, the window where you type commands. On Windows, search the Start menu for PowerShell. On macOS, search Spotlight for Terminal. On Linux, look for Terminal in the applications menu. Press Enter after each line and wait for the prompt to come back before typing the next.

On Windows, enter `py -3.12 --version`. On macOS or Linux, enter `python3.12 --version`. Look for Python 3.12.x, where the final number can vary. Remember the command prefix that worked. Wherever a command below starts with `python`, use that prefix on your computer.

Open the companion repository, choose taskflow from the branch menu, then choose Code → Download ZIP. Extract the archive. Open ch01, then start, and look for lab.py. You want the path of the folder containing that file. Copying the path of the archive itself would take you to the wrong place.

On Windows, copy the folder path from the File Explorer address bar. On macOS, select start in Finder and press Option+Command+C to copy its pathname. On Linux, copy the path from the file manager's location bar. Replace the text inside the quotes below with your own path. Keep just one pair of quotes.

```sh
cd "full/path/to/ch01/start"
```

Type `dir` on Windows or `ls` on macOS or Linux. Look for lab.py, taskflow and edualc together. If Python later says it cannot find lab.py, check this listing against the last folder in your file manager. Each chapter has its own start folder. On Windows you can run the first check like this:

```powershell
py -3.12 lab.py check-start
```

The general form is below. If you have already run the first line, go straight to the second. Read the lines above Matches before you look at the answer. They tell you which cards this particular run had available.

```sh
python lab.py check-start
python lab.py demo
```

```text
Ready: TaskFlow search and sample tasks.
T1 done Login timeout
T2 open Login button
T3 open Export report
Query: login
Matches: T1 T2
```

Find T1 in the input. The program read it as done, so you can set aside one explanation for this run. Now compare the last line against the IDs you wrote down. T2 belongs, T1 is extra, and T3 stayed out. Reporting only the number of hits would lose the identity of the unwanted task.

Use `pwd` in your terminal to check that the path ends in ch01/start. The neighboring ch01/end can run too, but it has its own data. Treat start as your working copy and keep end for comparison. To confirm that the starting program reproduces the defect, run `python lab.py test`. The starting test expects the old behavior.

### 1.2.1 If you could not find Python

On Windows, try `python --version`. If it already reports 3.12.x, you can use python in later commands. Prefer a maintained 3.12.x installation you already have. If you need a graphical installer, look under Files for a Windows or macOS installer that fits your machine. [Python 3.12.10 downloads](https://www.python.org/downloads/release/python-31210/)

Version 3.12.10 is an example of an older installer release. The 3.12.12 release page offers source archives. Downloading a source archive will not open the installer window described here. [Python 3.12.12 release](https://www.python.org/downloads/release/python-31212/)

On Ubuntu 24.04, first look for Python 3.12 in the system software center. With administrative permission you can run `sudo apt install python3.12 python3.12-venv python3-pip`. On another distribution, check its package manager. Open a new terminal after installation, check the version again and return to the folder in section 1.2.

The installer screens and individual platform procedures still await hands-on checks on each system. In Chapter 13 you will also check `python -m venv --help`, then `python -m pip --version` inside a separate environment. If a component is missing then, repair the installation with the same installer or add the corresponding system package.

### Pick up at the step that failed

If the terminal cannot find the interpreter, repeat the version command by itself. A version number shows that the terminal found Python. If the next complaint names lab.py, keep the interpreter you just checked and look at the folder instead. Reinstalling Python would leave you standing in the same folder.

Sometimes the archive opens into a folder containing just one more folder with the archive's name. Open that inner folder and look for ch01 there. A path containing spaces must fit inside one pair of straight double quotes. If you copied the path with quotes already attached, check both ends before you press Enter.

Three greater-than signs mean you have entered Python's interactive session. Python will try to read a directory command or a launch command as a Python statement. Enter `exit()` and wait for the terminal prompt to return. Run files from the terminal. Use the three signs when you want Python to evaluate an expression.

If you just installed Python, close the terminal window you opened for this task and open another one. Check the version, then enter start again. A new terminal may open in its default directory. It has no reason to remember where you stood in the other window. Once the check succeeds and the demo lists three tasks, continue there.

### Who is listening at the prompt?

In the window where you ran the check, start the interpreter by itself. If you have used py -3.12 so far, enter just py -3.12 here. Watch what happens at the left edge of the next line. The same window can pass your typing to different programs.

```sh
python
```

The three signs tell you that Python is waiting for a statement. Ask it to print a familiar name. This little experiment leaves your practice files alone.

```python
print("TaskFlow")
```

After TaskFlow appears, look at the next line. The three signs are still there. Python is waiting for another statement. To start lab.py from the terminal you need the command interpreter that first launched Python. Give it back control with the following statement.

```python
exit()
```

Your terminal prompt may include a dollar sign or a drive letter followed by a long path. The computer prints that part. The command boxes begin with the text you supply. If you see what looks like two copies of the prompt, check the start of the line you pasted.

Read the next command as three pieces before you run it. The first selects Python, the second names the file to run, and the last tells that file which job to do. Changing demo to test leaves you in the same folder. The same program receives a different request.

```sh
python lab.py test
```

The original working copy produced this line:

```text
PASS: reproduced the known bug. No repair attempted.
```

Read past the word PASS. Imagine showing a repair technician a ticket machine that prints two tickets when you press a button once. The technician tries the button and confirms your report. Would you take the machine home as repaired? This test succeeds when the teaching example still exhibits the reported fault.

Open the last few lines of lab.py and find T9 and T1. The file you used for the demo had no T9. The test creates a temporary pair of tasks inside the program and passes them to the search function. That lets you see how the function treats those inputs. To check whether a change to your data reached disk, run the demo that prints those data.

## 1.3 Ask the agent to find the line that chooses the IDs

Stay in the same directory. So far you have run the application that produces the list for your colleague. Launch the investigation with the command below. Predict what the stand-in will request. Would reading the task cards again tell you which condition put T1 in the list?

```sh
python -m edualc demo
```

```text
Offline stand-in requests: read taskflow/search.py
Local reader returns:
"""Return matching task IDs.
Book: Chapter 1, section 1.1
Run: python lab.py test
"""
def search(tasks, query):
    matches = []
    for task in tasks:
        if query.lower() in task["title"].lower():
            matches.append(task["id"])
    return matches
Script: title checked, status missing. No file changed.
```

Follow the change between the first two lines. First the stand-in names a file it wants. Then a program on your computer opens it. Everything from the triple quotes through return matches comes from the file. Open start/taskflow/search.py in a plain text editor and find the same lines yourself.

Find matches.append near the bottom. That line puts the current ID on the list. Move up to the if above it, one indentation level to the left.

Cover the last line of the printed diagnosis. Can you point to the field the condition reads? Where would you expect to see status if the program used it to decide?

```figure id=1.2 src=evidence
Cover the first command. Can you still tell which status the program read?
```

Use Figure 1.2 to choose which command you would need if someone challenged your finding. Running lab.py tells you the inputs and result of this search. Reading search.py tells you how the program chooses an ID. If someone shows you only the code, you still need to find out what status T1 had in their run.

The last sentence on the screen comes from the script. It recognizes a familiar piece of source and prints a diagnosis. It never asked to write and never saved a repair. Include the if condition alongside the diagnosis in your notes. A different spelling of the same condition could escape the script's check.

### Change one status

Open start/taskflow/tasks.json in the editor. Inside the square brackets, each pair of braces surrounds one complete card. Find the card whose id is T2. Change only the value of status on that card from open to done.

Keep the straight quotes, braces and commas. Save with Ctrl+S, or Command+S on macOS.

Predict the IDs before you run anything. Both login tasks are now closed. Which one still needs a colleague to take it?

Return to the same terminal and run `python lab.py demo`. First check the line describing T2. Once it says done, compare the last line with your prediction.

```text
T1 done Login timeout
T2 done Login button
T3 open Export report
Query: login
Matches: T1 T2
```

Under the agreement for this search, the space after Matches should be empty. Both T1 and T2 still appear. You changed one detail about T2. The program's own printout shows that it read the change, yet T2 kept its place in the list.

If the screen still says T2 open, compare the file path in your editor with the directory that pwd reports. If the program asks you to check the JSON, open the original file under end and compare the quotes and commas. Restore T2 to open in start, save, and rerun the demo. You should recognize the original three cards.

Close the book and sketch three boxes from Figure 1.1. Give the model or stand-in one box, the local agent another and the local file a third. Label the request, the allowed read and the text that comes back. Mark where the exchange stops. Now trace the route if the agent denies the read.

On the denied route, the agent should return the reason. No file text comes back along that route. Today's script demonstrates the read of one specified file. A full agent needs the permission decision in the figure. To repair a file, it would also need an operation that can write and a decision about who can approve it.

## 1.4 Why can a matching keyword still produce the wrong list?

Start the interpreter by itself with a command such as `python3.12` or `py -3.12`. At the three signs, enter the following expressions one line at a time. Use the T1 card to predict each answer before pressing Enter.

```python
"login" in "Login timeout".lower()
"done" == "open"
("login" in "Login timeout".lower()) and ("done" == "open")
```

The first line lowers the capital L, then asks whether login occurs in the resulting title. You get True. The two equal signs on the next line compare the words. Since done differs from open, you get False.

The third expression uses and, which requires both sides to hold. It gives False for T1.

The original program asks only the first question. As soon as it gets True, it keeps the ID. Trace T3 through Figure 1.3. Which question could stop it even if the program never opened the status field?

```figure id=1.3 src=compare
Which card passes both checks and enters the open list?
```

T1 drops out on status. T3 drops out on its title. T2 passes both checks.

Enter `exit()` to return to the terminal, then run `python lab.py demo export`. Both your paper list and the program should pick T3. What if export simply happened to match no closed tasks?

To distinguish those possibilities, mark the matching task done. Predict the new list before you check the result. Restore its original status when you finish so that the next person starts with the same cards.

### Narrow down a search complaint

“Search broke again” leaves several things open. Did the user get too many hits, lose a hit or find the right tasks in the wrong order? Did changing the case of the keyword matter? Leave the restored tasks in ch01/start and keep the search function closed for a moment. You can change the query without editing Python.

```sh
python lab.py demo LOGIN
python lab.py demo timeout
python lab.py demo report
python lab.py demo paper
python lab.py demo "Login button"
```

The final query contains a space. The double quotes tell the command interpreter to pass both words to lab.py together. Without them, the program would receive an extra argument. Compare that command with the one above it before you change anything in the program.

Cover both ID columns. Predict the open IDs first, then the IDs the current program returns. The recorded Matches lines from the original files give the IDs on the right. An empty entry is shown as “none”.

| Input | Expected open IDs | Observed IDs |
|---|---|---|
| LOGIN | T2 | T1 T2 |
| timeout | none | T1 |
| report | T3 | T3 |
| paper | none | none |
| Login button | T2 | T2 |

If you could send a colleague just two runs, which would you choose? Try timeout and Login button. Each matches exactly one title.

The first returns a closed task even with no other match nearby. The second finds a task that still needs work. Your colleague can set aside the idea that several competing titles caused the extra hit.

Compare paper with timeout. Both should give the user an empty list. One never matches any title. The other matches a title belonging to a finished task.

If your only check for an empty result uses a string of random letters, it may follow the first route every time. The other route can stay broken.

Write a report someone else could reproduce. Name the data and the word you searched for. Give the status that led you to exclude one particular ID.

Then give the complete IDs the program returned. Leave out guesses about a database failing to refresh. You have been working with files on your computer.

If you already write functions, consider a suggested fix. Someone offers to drop the first result from every list. That changes T1 T2 to T2 in the first row.

Before touching the code, apply the suggestion to the third row. What happens to T3, the only result your colleague needs? Circle that row for the person changing search in Chapter 8.

Could someone given just the last column tell that T1 was done? They would have no way to get that fact from the ID alone. Keep the input, the agreement and the observed list together so another reader can judge the report independently. When you call a model later, you can decide which of those pieces it needs.

### Keep a new input you can predict

Imagine a colleague who remembers only the first three letters of a title. Ask what they expect when they enter part of a word. Do they want every open task containing those letters, or must the search find a whole word? Their answer changes how you would judge the result, even with identical cards.

TaskFlow currently counts a continuous sequence of the query letters anywhere in the title, regardless of case. Try the following line with the original files.

```sh
python lab.py demo log
```

The recorded last line was Matches: T1 T2. Trace the three letters across the start of both titles. Under a whole-word rule neither title would qualify. Under today's agreement both pass the title check, and status should exclude one. A short example can tell an agent exactly which existing behavior a repair ought to preserve.

When someone proposes a change, you can ask whether searching for part of a word still works. Even without reading every symbol in the patch, you can run this input and point to a specific difference.

### Leave a record someone else can check

```figure id=1.4 src=cheat-sheet
Which input, command and condition would let a colleague reproduce the fault?
```

Use Figure 1.4 to assemble the keyword, the complete matching IDs and the status of each one. A colleague can work out which ID is extra or missing and inspect the selection condition. A model's diagnosis alone leaves open whether it read a file. A passing test also needs context. Read what the test set out to prove.

Stay in ch01/start for the exercises and quiz. Restore the three original cards when you finish. Keep the search code with its defect in place. In Chapter 2 you’ll inspect the question sent to DeepSeek and see what changes when you ask a follow-up.
