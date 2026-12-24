## 6.1 Which search received your question?

“Found it. Line six of the old example has lower in it.” Your partner opens the file, and there it is, a line of Python that converts a title to lowercase. Close the file for a moment.

If you change that line alone, will TaskFlow return a different list when you search for Login? Write down your prediction and leave room beside it for the result.

Two people can sit at the same keyboard and mean different things by “search.” Someone using TaskFlow types login and wants task IDs. Someone using Edualc types Locate lower and wants to know where to open the source code. The first search examines task titles.

The second examines individual lines in the exercise files. If an answer starts with T1, write “task” beside it. If it says search.py:8, write “source.” You will need both kinds of answer to investigate the complaint about completed tasks.

Open ch06/start from the companion repository. Keep that copy for your implementation. In a second terminal, change into ch06/end to establish a baseline with the finished program.

Write the working directory beside your prediction. Each copy contains files with the same names, so the editor tab labeled search.py gives you only part of its address.

```sh
python lab.py demo
```

Compare these two lines with your terminal. The recording calls the demo function directly from the same directory.

```output trace=demo.json
```

Read the words to the left of the vertical bars first. The called record tells you which file supplied the function that just ran. The matches record gives you the IDs of tasks whose titles contain login.

Open taskflow/tasks.json and check the status of T1 and T2. One is done and the other is open, yet both appear. Keep the two IDs in order on your paper.

Later chapters will change this behavior. For this experiment you need to be able to recognize it again.

Open taskflow/main.py and find these statements. In the file, several lines that prepare the task data come between them.

```python
from . import search
ids = search.search(tasks, "login")
```

The **entry import** is the line that brings the search module into the program that starts TaskFlow. Find search on that line. Python gives the current module a name it can use to refer to another module. The dot tells Python to start in the package containing main.

Since main lives in taskflow, Python looks for search in that package. Now follow the name down to the call. To the left of the dot sits the module you just imported.

To the right sits a function belonging to that module.

Try renaming the module on paper. If the import read `from . import search as finder`, how would you spell the call?

You would write finder.search and pass the same two arguments. Only the name available inside main has changed. The file on disk still has its original name, and the function defined inside it is still called search.

Follow those names through Figure 6.1.

```figure id=6.1 src=imports
Trace each arrow in the entry file. The last step requires a run.
```

Why run the demo once you have found the import? The import tells you which module the entry module intends to use. You still need to know whether this action reached the function call.

In demo, find the line that prints called. It comes after the search function returns and reads the path from the very module used for that call. If the function raised an exception, execution would never reach the print.

The demo shortens the path so that someone else can compare recordings without knowing your home directory.

In a temporary copy, edit only taskflow/legacy/search.py. Change `return title.lower()` to `return title.upper()`. Predict the two records again, then start a fresh Python process and run the demo.

Compare each record with the baseline and restore the old example. If the IDs changed, check the parent directory shown in the editor and the working directory of the terminal. The legacy example is perfectly readable Python.

You can change what its function would return without affecting a call that never reaches it.

Now redraw the arrow as though main imported search from .legacy. What would happen at the call? The old example defines normalize.

Main asks its module for a function named search. Following the filename gets you only as far as the module. In Listing 6.1, point to the line that reads the task data, then find the one that passes those data to a particular function.

```listing id=6.1 file=ch06/end/taskflow/main.py region=*
```

Close main.py and work backward from the two files named search.py. One defines a function that takes tasks and a query. The other defines a function that takes one title.

Suppose the only clue you had was that the caller supplied two arguments. Which definition would you inspect first? Open the entry module again and compare your guess with the actual function name and arguments.

Reconstruct the matches record by hand. Copy the three titles from the task file in order, leaving out their statuses. Write login next to the list and lowercase each title as the running function does.

Read each converted title from left to right, keeping its ID if it contains the query. Now try the same exercise with the old normalize function alone. Give it one title and you get back a string.

Where would the two IDs come from? Both files can contain a lowercase conversion while only one implements the search that produced your list.

```callout kind=pitfall
An interactive Python session can keep a module it imported before you edited the file. For a before-and-after comparison, save the file, check your working directory, and launch a fresh demo for each run. Each action controls a different part of the experiment.
```

Return to the prediction you wrote before the demo. On the left, copy the exact path of the file you changed. On the right, copy the path that appeared after called. Align the two strings at the left margin and underline the first directory component where they diverge.

This comparison explains why the experiment was worth doing even if both runs looked identical. Had you kept only the task IDs, a different implementation returning the same two IDs would fit your observations just as well. The path gives your partner a way to distinguish those explanations using the same two runs.

## 6.2 Give each hit an address

A **source hit** identifies a file and a line containing the search text. Last chapter you could read a known file by its key. Now you want every place the word lower appears.

Start with four allowed names on paper. They are legacy/search.py, main.py, notes.txt, and search.py. The task data help demonstrate the application, but locating a source line takes no task records.

The reader keeps those four names in FILES. Dropping another file into the directory leaves the search unchanged.

Follow legacy/search.py from the root. You pass through legacy before you reach search.py. Suppose legacy is a **symbolic link**, a name that points to a different directory.

The final file might exist there and might contain exactly the kind of Python you expected. Asking only whether the final file is a link would miss the turn at its parent. Point to each object the reader must inspect in Figure 6.2.

```figure id=6.2 src=bounds
Start at the local root. Stop at the first linked component before opening anything below it.
```

Try the following in a Python session in your practice copy. A Path represents a location. The slash joins the next name to the location on its left.

Each call to is_symlink asks about one particular location. Neither call reads the contents of the file.

```python
from pathlib import Path
root = Path("taskflow")
directory = root / "legacy"
leaf = directory / "search.py"
print(directory.is_symlink(), leaf.is_symlink())
```

Write the results beside the directory and file in the figure. If either answer is true, stop at that position. If both are false, the last position must still be an ordinary file before you read its text as UTF-8.

If your system cannot create links, try three folded cards labeled “taskflow, ordinary directory,” “legacy, link,” and “search.py, ordinary file.” Unfold the cards in order. At which card can you reject the request without seeing what the last card says?

In ch06/start, open edualc/search.py and find read. Replace its placeholder raise statement with the following body, indented inside the existing function. Check the full name against FILES and inspect the root itself before starting the loop.

The first component of a relative name begins one level below the root. Resolving the whole path before inspecting it would hide the link you want to recognize. This exercise uses a local directory you control and assumes the tree stays still during a lookup.

```python
if name not in FILES or root.is_symlink():
    raise ValueError("outside the exercise")
path = root
for component in Path(name).parts:
    path = path / component
    if path.is_symlink():
        raise ValueError("linked path")
if not path.is_file():
    raise ValueError("expected an ordinary file")
return path.read_text(encoding="utf8")
```

Save the reader, return to the terminal in ch06/start, and run the tests.

```sh
python lab.py test
```

Read the test names before the summary. A hit goes through the list of names, the component checks, the file read, and the split into lines. If a test reports NotImplementedError, look at the directory in the traceback.

Did you save the function in the starting copy? On a system that cannot create symbolic links, the corresponding test is skipped and lab.py still exits with code 1. Record which ordinary-file checks ran and which link case was skipped.

Your paper cards explain where the reader should stop. They cannot tell you what happened on that platform.

Try three request cards. The first says notes.txt and should yield one line of English. The second says ../notes.txt.

Its final component looks familiar, but the full name has no entry in FILES. The third says legacy, a directory that was never registered as a readable file. Circle the earliest decision for each request.

If your second card got as far as opening a file, move the name check earlier.

Start Python again from ch06/start. Split the text into lines and use enumerate to give the first one the number 1. The unit here is a line. A condition that uses lower twice on one line still gives the reader just one place to open.

```python
from pathlib import Path
from edualc.search import FILES, read
root = Path("taskflow")
for name in FILES:
    lines = read(root, name).splitlines()
    for number, line in enumerate(lines, 1):
        if "lower" in line:
            print(name, number)
```

This version prints the addresses directly. The finished hits function keeps the filename and number together so selection and display can share the complete list. Cover the source text and inspect just the addresses.

One belongs to an old example, one to a note, and one to the running file. Every address answers the question about spelling. To choose among them you need the import from the entry module.

Suppose the interface has room for just one result. In a Python session under ch06/end, try the following limit.

```python
from pathlib import Path
from edualc.search import locate
locate(Path("taskflow"), 1)
```

```output trace=limit.json
```

Cover the select record and everything below it. Can you reconstruct the other two addresses? You know how many were hidden, but the count has no filenames.

Uncover the remaining lines. The script could choose the running file because it kept every hit for selection and sliced only the list used for printing. On paper draw two boxes, one for selection and one for display.

Put the slice brackets on the box where they belong.

Make a separate copy of your completed starting directory. Add a blank line at the beginning of notes.txt and leave every other file alone. Predict three quantities before running the loop again.

How many files contain the query? How many lines contain it? What line number now appears beside the note?

Put the old and new addresses side by side. A blank line takes up a number even though it never appears in the output. If the address stayed put, check whether you discarded blank lines before numbering.

On the matching line in the note, put a second lower after the first, separated by a space. Now move that second word onto its own line. Compare the number of occurrences with the number of matching lines after each edit.

A substring test gives one true or false result per line. Two occurrences on one line give the reader one address to visit. The same two occurrences on different lines give two addresses.

Hand someone a slip marked “line eight.” Both the entry import and the search condition occupy that line number in their respective files. Add the filename and try again. What if your partner has the copy you edited?

Record the working directory, the time of the lookup, and the matching text alongside the address. When you revisit a line, compare its contents before relying on its old number. Return to the finished directory and look up the text yourself.

```python
from pathlib import Path
from edualc.search import hits, read
root = Path("taskflow")
for name, number in hits(root, "lower"):
    print(name, number, read(root, name).splitlines()[number - 1])
```

Look at the subtraction in the final expression. A person reads line 1, while the list stores that line at index 0. Test this first on the one-line note.

Without the subtraction you would request a second item. In a longer source file that mistake might silently show you a neighboring line of plausible Python. Keep the original number for display and convert it only when retrieving the text.

Try hits with taskflow_missing_term_xyz and inspect the length of the list. Try uppercase LOWER next. The source reader checks whether one string occurs in another exactly as written.

Compare that with the task search, where the code lowercases strings before comparing them. If a teammate says the search ignores case, ask which input and function they tried.

Finally try three nonnegative display limits, zero, one, and a number greater than the total hits. Import locate from edualc.search and use `locate(root, 1)`, replacing the second argument each time. Predict how many addresses will appear, how many will be hidden, and which file will be selected. The displayed and hidden counts should add up to the same total in all three trials.

## 6.3 Pass the reason for your choice to the next step

In Chapter 4 the scripted stand-in could begin by requesting a known file. Now its first request produces several candidates. Write its actions on four slips in order.

Search for lower. Read the entry import and select a candidate. Read the matching line in that candidate.

Report the location. Turn the third slip face down. With the first two you can explain which candidate the entry module suggests, but can you quote the condition exactly?

Turn over the third slip before adding that quotation to your answer.

Enter exit() to return to the terminal. From the finished directory containing lab.py, run the question once.

```sh
python -m edualc ask "Locate lower"
```

The following recording calls the same locator directly. Compare your terminal with it, marking the path, the line number, and the reason for the choice separately.

```output trace=locate.json
```

The first 6 belongs to the old example. The 8 beside main.py belongs to an import in the entry module. The last 8 belongs to the matching condition read from the running file.

Try adding a blank line at the top of the old example in your practice copy. Predict which number will move before asking again, then restore the file. That blank line leaves the function’s behavior alone while giving you a way to test whether the locator computed the addresses during this search.

How does the script get a filename from the entry module? Open locate and find ast.parse. Python parses source text into a tree whose nodes represent parts of the program.

Here the script looks at import statements at the outermost level of the entry module. It recognizes the form used by the example, extracts the name from the relative import, and reads the statement’s own lineno. That is where the 8 beside main.py came from.

A comment resembling an import would not supply that node. The locator understands a limited import form. If you give it a different entry module and it reports no supported match, open that entry module and follow the import yourself.

Try leaving a historical note in the description in main.py in your copy. Say that the legacy example once handled searches. Leave the import and the call intact.

Run the locator and look for a record showing that the old module ran. What does the note establish? Someone wrote those words in a file.

Restore the file, then write “I think the entry module chose the old example” on paper. Label the first item as file text and the second as a guess. Give the path printed after the actual call its own label so another reader knows how you obtained it.

Hand a partner just the hit records. Ask which files deserve inspection. Then hand over the select record and ask for an arrow from the entry module to a candidate.

Your partner can now draw that connection without ever having seen the comparison. Add the read record and ask which two strings the condition compares. To explain whether status affects the final list, your partner still needs the surrounding function, particularly the line where it appends an ID.

An address can settle where to look while leaving the behavior of the whole function open.

Close the one-shot command and begin a learning session.

```sh
python -m edualc --learn
```

Enter Locate lower, followed by /trace. The earlier ask command ran in a separate process. Asking again gives this session its own lookup to show you.

Mark the resulting record “scripted.” The local script fixes the query word, the reading order, and the form of import it understands. With a live model, you would have to inspect the tool requests from that particular interaction to learn which candidate the model chose. This offline run lets another person repeat what the locator did.

Imagine handing tomorrow’s investigator nothing but the task IDs. Their question is which file received the query. What else would let them check?

Give them the directory containing the entry module, its import and call, and the module location printed during that same run. Attach the legacy hit and ask them to rule it out. If they try to use the IDs as proof of a module location, imagine both candidates returning those very IDs.

Which piece of paper would still distinguish them?

Now change the case question. Your partner wants to understand why two tasks were returned together. In addition to the location, they need the input titles and statuses, the full matching function, and the query string.

With those they can replay the calculation. Try exchanging one item between the two cases. Which conclusion has lost its evidence?

When you ask a coding assistant for help, deciding which question you need answered makes it easier to tell which file or observation should accompany its answer.

For one last test, copy the contents of the running file over the legacy example in your temporary copy. Leave main.py alone and run demo. Both lower lines now have identical spelling and indentation.

Ask your partner to reverse the order of the candidates before handing them to you. Follow the relative import and check the module’s __file__ after the call. If reversing the order changes your answer, return to Figure 6.1 and write the package name beside the import arrow.

Once the candidates have identical contents, ask your partner to hide the paths and show you only the matching condition from each. You could still explain how the expression treats uppercase letters in a title. You could even apply it to a title yourself. What you have lost is the ability to point to the particular copy Python used.

Now uncover just the names of the parent directories. This gives you two distinguishable addresses again, but either file could in principle be imported by a program. Open main and identify the directory relative to which its import is resolved. Finally, place the observed module path beside that choice and check whether the two agree.

Use Figure 6.3 to put the source observations alongside the evidence from execution.

```figure id=6.3 src=cheat-sheet
Cover the right column and supply evidence for each step, from the first hit to the file used during execution.
```

In the first exercise, treat the new directory and its note as material for inspection. Write “entry module still needed” beside the hits. In the second, add the entry module and the execution record.

Explain to a partner how identical file contents can still live at different locations. Keep the relative path you verified. Next chapter you will put it in a proposed change and look separately for permission to write there.
