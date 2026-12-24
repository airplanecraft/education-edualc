## 13.1 Assemble one assistant from twelve chapters

Your colleague wants to use the version of Edualc that can resume two interrupted tasks. She has her own tickets. Which files would you give her?

Copying your last working directory would give her yesterday's tickets and unfinished approvals. Sending her the companion ZIP would give her the chapter starters, including the original version of the code you repaired. Start with one file you can account for, then follow it all the way to her machine.

Open a terminal in ch13/start inside your extracted companion. Use the Python interpreter you set up for local MCP in Chapter 7. Run `python lab.py check-start`. Write down the directory and complete interpreter path under **development**.

If the path belongs to a different Python installation, replace the first word of the command with your Chapter 7 interpreter and try again. Keep this terminal open. Later you will write another path under **installed**. Both programs can be called python, even in two terminals with identical prompts.

At the top of the companion, open modules.json and find ch03. Its modules list names session.py. Find the highest numbered directory under my-build/ch03 and open its session.py and manifest.json side by side. One file contains the instructions Python will execute.

The other is the receipt from saving that revision. Look for ch03 as the chapter, ch03-v1 as the interface and `python lab.py test all` as the test. A result that says passed becomes meaningful when you know which test ran on which file.

A **build manifest** collects this information for the whole assistant. For each chapter it tells you where the selected modules came from and records a digest, a value calculated from the bytes of a file. Figure 13.1 follows one chapter into that collection. Try filling in a row on paper with the chapter number, saved location and filename before you run the assembly.

```figure id=13.1 src=sources
Follow the Chapter 3 module into the build. Where would you go back if its source ended in end?
```

Suppose you have saved Chapter 3 twice, then changed three more lines in start. Which revision will Listing 13.1 select? Read the condition on folder names and the expression inside max. The code treats 10 as a larger number than 9.

It considers saved directories only. To include the three lines, run `python lab.py test all` and `python lab.py save-part` in ch03/start. Look for the new number before returning to ch13/start.

```listing id=13.1 file=kit/assembly.py region=collect
```

Run `python lab.py assemble --mine`. Follow the Chapter 3 source path in the output back to your saved file. Open the build directory printed at the end. Its edualc folder holds the assembled package.

Beside it, manifest.json records the origin and file digests under parts, then the expected package files under installed. Two people can independently save identical code. Equal digests let you compare their files. The origin entry tells you which saved location this assembly used.

Try a missing chapter in a separate copy of the entire companion, including my-build. Rename the copy's my-build/ch03 directory to ch03-away. From the copy's ch13/start, repeat the assembly.

Identify the missing part in the message. Restore the name and check that the next assembly selects the same saved revision. Back in your original companion, a genuinely missing chapter needs a tested save from its start directory. To inspect the supplied examples instead, `python lab.py assemble --reference` explicitly selects the end directories.

Label that result reference. The collector also stops if two modules need the same destination filename. Allowing the second copy would erase the first module from the package.

## 13.2 Build a wheel and locate the installed code

Look at the assembled edualc folder. You can open session.py and read your code there. Your colleague needs a file she can install, plus a way to check what Python loads when she starts the program. A **distribution wheel** is a file with a .whl extension containing the Python package and the information its installer needs.

The **import origin** is the location the running interpreter chose when it loaded a module. You can record the wheel before sending it. You can measure the import origin only in the environment that runs it.

Figure 13.2 shows three things you will encounter in this directory tree. One wheel contains Edualc. Another contains flit_core, the build tool that makes the Edualc wheel.

TaskFlow has its own main.py, which reads tickets and produces views. If your colleague asks where a change to the board title belongs, point to the project in the figure. If she asks which file she should install to run your assistant on a different project, point to the wheel containing Edualc.

```figure id=13.2 src=packages
Which wheel builds the assistant, and where would you look for a change to the board title?
```

Return to the original ch13/start and run `python lab.py build --mine`. The builder uses the current self-built assembly, recalculates the digests of its source files and reads its pyproject.toml. It loads the build tool from the wheelhouse in the companion. This step works offline.

Record the output wheel path and digest. If a message names a changed source, find out whether you edited a chapter starter or the temporary assembly. Carry a change you want to keep back to its chapter, test it, save it and assemble again. That gives the next build a source you can recover.

Open the outer manifest.json again. Its wheel entry names the file and sha256 records its digest. The same filename can appear in builds made on different days.

If a copy was cut short during transfer, comparing the wheel digest catches that before installation. If someone later edits session.py inside the installed environment, the original wheel can still pass its check. Which record would let you narrow the change down to that module?

```figure id=13.3 src=imports
After the assistant starts, locate its package and compare the installed files with the manifest.
```

Run `python lab.py install-check --mine`. It checks the wheel, creates a virtual environment outside the companion and installs the wheel there without contacting a package index. Copy the printed Python and Package paths under **installed**. Figure 13.3 gives you a way to repeat the location check.

Copy the following command, replacing its first word with the complete installed interpreter path. Quote a path containing spaces. In PowerShell, put an ampersand before the quoted executable path.

```console
python -I -c "import edualc; print(edualc.__file__)"
```

The interpreter prints the file it imported. Isolated mode, selected by -I, leaves the working directory and user-supplied Python search paths out of this lookup. Compare the resolved file location with the environment directory. Two paths that start with similar text can lead to sibling directories. Listing 13.2 compares their actual directory relationship.

```listing id=13.2 file=kit/install.py region=verify
```

Read the last comparison in the listing. Each side maps filenames to digests. Comparing the entire mapping detects an extra top-level file as well as a missing file or changed contents. Now predict what the same isolated import will print with your development interpreter.

Try it. An import error or a different location tells you something about that interpreter's environment. Restore the complete installed path to repeat your original observation. For the next lab command, go back to the development interpreter that has MCP.

## 13.3 Reject the board draft and resume with fresh approvals

In ch13/start run `python lab.py acceptance --mine` with the development interpreter. This driver organizes the experiment. It starts the installed assistant by its absolute interpreter path, checks its build ID with /status and runs /check and /team.

If lab.py cannot import mcp, compare the interpreter you just used with the development entry in your notes. Write down the project name beside the rule returned by the team lookup. Without the project name, a perfectly reasonable rule could belong to another team.

Find the first board write request in the transcript. Read its identifier, then read the final line of the proposed board function. The heading changes to Board, but the function still returns two empty lists.

How would that page look to someone who has work waiting? The driver obtains this draft from first-attempt.json, which records a real model run. The following commands are examples of what the driver sends inside its work session.

It has already sent them for you. W1 was the board request in the recorded acceptance run. Use the number beside board in your own transcript when following along.

```text
/tasks select board
/diff
/reject W1
```

After refusal the driver checks the phase and compares the board file's digest with the one it measured before dispatch. The file must still have the original contents. Next it replaces the draft with the parallel run's corrected board from view-runs.json. It has checked that the serial run produced identical final source for each role.

Look for the new return statement in the second diff. It finally asks both ready and waiting about the requested project. What should happen if someone approves the number from the first diff?

```text
/tasks resubmit
/diff
/approve W1
```

The last line deliberately uses the old number. The driver verifies that the replacement still has its fresh request, its phase still requires a write and the on-disk board still has its original digest. In the recorded run the replacement was W3.

The model supplied the two drafts during earlier runs. The acceptance driver chooses the decisions now and the installed program enforces them. You can repeat the experiment offline without a key.

Draw two rows headed cli and board. Just before the interruption, the cli write has been approved and its test is pending. The corrected board write is still pending. Cover the next part of the transcript and mark the next permitted action for each role. How would you detect an accidental second cli write if it wrote exactly the same text?

The interruption here is an orderly process exit followed by a new process. The driver sends /resume and checks that each role gets a fresh identifier. The cli needs only its test.

The board needs a write approval, then a separate test approval. The driver compares the cli file's modification time across the restart and checks that both tasks finish. These observations catch a repeated write that a final read of the text could miss.

Under my-build/accepted, open report.json in the directory named for this build. Read model_review in order. In the recorded run rejected was W1, resubmitted was W3, approved_write was W6 and approved_test was W7.

For your run, copy the four actual values next to their field names. Which request did recovery replace? Point to unchanged_on_refusal for the untouched original file and stale_blocked for the attempted use of an expired number.

### A historical request to read one line

```figure id=13.4 src=decisions
Follow the recorded read request. Which run owns the tool result already stored in the file?
```

Open tool-call.json at the top of the companion. Find model, then look for tool_calls inside the recorded standard output in steps. The model proposed read_line with key set to line.

The original record also includes the code returned by the tool at the time. Some quotes have backslashes because a message is stored as text inside another JSON document. Decode the outer JSON before interpreting the inner message.

Follow Figure 13.4 from that historical call identifier to the installed assistant's current decision. The driver reads the last line of the decision as JSON and checks that approved is the Boolean false. The old tool result remains legible in the recording. Whose decision would you attribute to the model if you mistakenly counted that old result as a fresh execution? The current refusal is a local replay decision.

The driver commits the completed branches, merges them and asks the installed assistant to evaluate the combined entry point. An intentional wiring fault sends every board request to Web. Web passes by coincidence.

API and Docs fail both board columns. After passing the requested project through, all three must pass. Compare routing with corrected in the report.

Alongside the report, the accepted folder holds the wheel, manifest.json and receipt.json. The receipt records digests for those three files. A later repair to recovery needs a new assembly and acceptance run so the recorded behavior belongs to the wheel you deliver.

## 13.4 Install the accepted build from a handoff directory

Keep the development terminal in ch13/start and run `python lab.py select-build --mine`. Selection finds the accepted folder for the current build, checks its receipt and matches the report to the wheel. It copies the release into a fresh handoff directory and prints the absolute path. Open a second terminal in that directory.

Both terminals now have a file called lab.py. The first handles the developer's saved chapters. The second is the entry point your colleague will receive.

Look around the second directory before running anything there. You have lab.py and release, including the accepted wheel and report. You have yet to choose the project you want to send.

The receiver needs a delivery.json describing that project as well as the release. If you have already tried verify-release and it reports a missing delivery.json, return to the first terminal for the project and export steps. An empty file with that name cannot identify a project.

In the first terminal run `python lab.py init-repo --integrated`. It prepares the warm-up TaskFlow project with both views merged and the routing fixed. Write down its main worktree and HEAD, the commit currently checked out there. In that main directory, run `git status --short`.

A clean tree gives you no entries. Run `git rev-parse HEAD` and compare its output with the commit ID you wrote down. Return to ch13/start afterward. The companion's root directory, even if you keep it in Git yourself, is a different project.

| Location | What you can do there | Evidence to keep |
|---|---|---|
| ch13/start | Select a build and export a project | Selected build ID |
| TaskFlow main worktree | Inspect the committed project | HEAD and clean status |
| Handoff directory | Verify the delivery and install it | Delivery manifest |
| Installed environment | Run the packaged assistant | Interpreter and package paths |

If a command seems to have disappeared, check the working directory with `pwd` or PowerShell's `Get-Location`. The receiver has no reason to know where chapter snapshots live. Replacing its lab.py with the developer's copy would make it depend on those missing directories.

In ch13/start run `python lab.py export`. The chapter starter remembers the selected handoff and the main worktree it initialized. The exporter checks the commit state, exercises both views, copies the project files into delivered and writes delivery.json. An existing delivered directory can mean you already exported this round.

Keep the first handoff. To make another delivery, select the build into a new handoff and export there. Your colleague can still verify the earlier one against its own manifest.

Use the second terminal for the receiver's three commands. Run each to completion before continuing.

```console
python lab.py verify-release
python lab.py install
python lab.py handoff-check --target delivered
```

The first checks build identity, wheel digest and listed files. The second installs into a fresh temporary environment and prints its paths. The third checks those files and the installed package again, runs the assistant's own check and exercises the delivered project.

Compare the second command's import location with your earlier installation. Expect a different environment directory. Compare the build ID and wheel digest too. Those values should agree.

If verification names a changed file, compare that file with the original export. If verification succeeds and installation fails, identify whether the first failure occurred creating the environment, running pip or importing the package. Include that command and working directory when describing the failure to your colleague.

## 13.5 Deliver a board your colleague can open

Each PASS line from handoff-check names a project. Follow the Web line to its board.html, then open the pages for API and Docs. You can paste the full paths into your file manager if the terminal does not make them clickable. An old browser tab might still show the last Web board you opened. Match the project in the terminal, the new page's path and the tickets you can see in its columns.

In the recorded default run Web had T5 ready and T8 waits for T5 in the waiting column. API had T8 and T9 ready and nobody waiting. Docs had two empty columns.

Find each project in delivered/tasks.json and check the explanation for each row. A ticket called T8 appears in two projects. If your colleague asks whether she can pick it up, what further detail do you need from her?

Read a ticket across as identifier, status, ordering value and prerequisite identifier. Pick one project. Collect its completed identifiers, then visit its open tickets in order. A ticket can start when it has no prerequisite or when that prerequisite appears among this project's completed identifiers.

Otherwise it belongs in the waiting column, together with the identifier it needs. A completed ticket can unlock another without appearing in either column itself. Cover the Web result and work it out on paper. If a prerequisite in Web and a completed ticket in API happen to share an identifier, what would go wrong if you pooled the completed tickets before doing the calculation?

There are two ways for the receiver to observe that calculation. TaskFlow's command line prints the ready identifiers in order. For an empty ready list it prints EMPTY.

The board view writes HTML with two lists. For an empty column it writes a list containing no items. Imagine checking Docs by searching its HTML for the word EMPTY.

You could reject a correct empty board. The receiver extracts each column's list items, decodes HTML escapes to recover the visible text and compares the two ordered lists separately. A search for T8 anywhere on the page could pass even when the ticket appears in the wrong column.

```figure id=13.5 src=delivery
Identify the four things to copy. At which step does the recipient create a new environment?
```

Use Figure 13.5 to take inventory. The receiver runs lab.py. The release directory contains the wheel, supporting scripts, report and replacement ticket samples.

The delivered directory contains the target project. The fourth item, delivery.json, ties those files to a build ID, mode, wheel digest and project commit. Compare commit with the main worktree's HEAD from Section 13.4, then find the entry for delivered/main.py.

One value tells you which committed project supplied the source. The other lets you compare the received file with the exported bytes. The delivery omits the project's .git directory, so its history stays with the development worktree.

Look through the exported project. Alongside tasks.json are main.py, core.py, cli_view.py, board_view.py and check.py. Where is the page your colleague just opened?

TaskFlow writes a fresh board to a temporary location each time you request one. Close the old tabs and reopen a page from this run. Check the ready order and the full waiting reason.

If an entire project shows Web's tickets, trace the selected project through the entry point. If the project is correct but two tickets are reversed, compare the ordering values. If only a waiting reason is wrong, follow that ticket's prerequisite inside its project.

## 13.6 Change the sample and repeat acceptance elsewhere

Create an empty directory outside both the companion and the original handoff. Copy just lab.py, release, delivered and delivery.json into it. Open a third terminal there. A previous installation may have left an environment.txt in release.

It contains a path from that machine. Run install again so the path describes the new installation. Leave every virtual environment where it was created.

Repeat `python lab.py verify-release`, `python lab.py install` and `python lab.py handoff-check --target delivered` in that order. Write down the interpreter and imported package locations. On two Unix-like systems, both interpreter paths may end in bin/python.

Compare them from the beginning and identify the directory that belongs to this installation. Check the default board before you change the tickets. That gives you a result from the new directory under the same conditions as the original handoff.

Now open release/profiles/alternate.json. Web, API and Docs still exist. The ticket states and prerequisites have changed.

Write one line per project. Record which tickets are complete, which prerequisites that satisfies and which project has no tickets at all. Predict both columns, including their order, before running the alternate check.

```console
python lab.py handoff-check --target delivered --profile alternate
```

The receiver makes a temporary copy of the delivered source and replaces tasks.json inside that copy. The delivered data and its manifest remain available for another default run. In Web, trace T8 back to T5 and compare T5's status in the two samples.

What change makes T8 move out of waiting? Look at the API ticket with the same identifier and inspect its own prerequisite. The two projects can produce the same ready list by different routes.

Here is the recorded alternate run. Use the page paths printed by your own terminal to inspect the boards. The temporary paths in this excerpt have been shortened.

```output trace=alternate.json
```

Make a separate disposable copy of the four handoff items. In that copy only, append a comment to delivered/core.py. Predict the first command that will notice. Run `python lab.py verify-release` there and record the filename in the error.

A comment can leave the ticket calculations unchanged while changing the bytes covered by the delivery manifest. Return to the untouched receiving directory and repeat verification. If the edit were a repair worth delivering, you would make it in the development worktree, test it, commit it and export a new handoff.

For a second experiment, create a temporary directory with a package of your own called edualc, containing an empty `__init__.py`. From the directory containing `edualc`, query `edualc.__file__` with the installed interpreter, first in ordinary mode and then with `-I` as in Section 13.2. Hold the interpreter and directory fixed. Which location changes when you change the import mode?

The companion's solutions/ch13_ex2.py takes the complete installed interpreter path as its argument and reports the environment prefix and isolated import location. Keep those two values with the path you passed in. They answer where Python loaded the package. Checking its contents still requires the manifest.

Close the book and ask a partner to give you only the four delivery items. Starting in an empty directory, identify the source mode and project commit, install the assistant and predict both columns for another sample. Give your partner the ready identifiers, waiting reasons, actual page locations and received wheel digest. Can they repeat your check without access to your development directory?

Trace any missing input back to the export step. Keep the accepted build and its saved records for Chapter 14. There is no new chapter module to save here. Next you will organize two workers yourself and deliver a different project with the assistant you have just verified.
