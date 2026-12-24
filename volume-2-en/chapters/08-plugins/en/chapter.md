## 8.1 What travels with a plugin?

“Will it catch an empty title?” Jo asks. You've sent her a file that tells reviewers to check the title on every task. She can read the instruction aloud, but she can still save a card without a title.

The check that can stop her lives in a different part of the assistant. She also wants to ask the rules service from Chapter 7 what she needs before she starts work on Docs. Which files should she take to the new project?

A **plugin** brings a group of capabilities into a host program. Here the host is the lab assistant. A **plugin manifest** is the file the host reads to learn what the package contains.

You'll give Jo one directory with a manifest inside. She'll be able to inspect it, install it and choose when to turn it on. To answer her question you'll need to try an empty title even after the package has passed inspection.

Open ch08/start in your copy of the companion ZIP. Use Python 3.12 and run `python -m venv env` there. The env directory holds a separate interpreter entry point and the packages for this lab. On macOS or Linux run `source env/bin/activate`. On Windows use Command Prompt and run `env\Scripts\activate.bat`.

If you're in PowerShell you can enter `cmd` first. The lab uses the same MCP SDK version as Chapter 7. With the dependencies already available in a local wheels directory, use the second command below. The first command is the alternative for an environment with package-index access. You only need one installation.

```sh
python -m pip install -r requirements.txt
```

```sh
python -m pip install --no-index --find-links wheels -r requirements.txt
```

```sh
python -c "import sys; print(sys.executable)"
```

Save the full path printed by the last command. You'll use it to start a program in another directory later in this chapter and can check it again during assembly in Chapter 13. Once the dependencies are installed, the rules lookup runs on your computer.

Run `python lab.py check-start` from ch08/start. Look at the name and service fields it prints. One names the whole package.

The other tells you which file to open inside team-kit. Find the Docs entry in that file. What conditions does the table store for Docs? Keep your answer for the first time you get to ask the running service.

```figure id=8.1 src=tree
Follow the member names from the manifest. Which file looks up a project?
```

Trace each member in Figure 8.1 back to its reader. The assistant reads review.md as text. A Python child process runs server.py. The title check runs inside the host itself.

The manifest chooses a check the host knows by name. A new name in that field would require the host to recognize another implementation. You'll work with the trusted package supplied in the ZIP. Its declaration tells you which program would run when you approve it.

Cover team-kit/plugin.toml and try writing its five lines on paper. Give name, version, skill, hook and service a quoted string each. Uncover the file.

The skill names review.md, the hook names require-title and the service names server.py. If you wrote review.md beside hook as well, open that document. Where could Python pass it a title and receive a true or false answer? You'll supply that function in the host in the next section.

```listing id=8.1 file=ch08/end/edualc/plugin.py region=inspect
```

Listing 8.1 takes the directory that contains plugin.toml and resolves it to an absolute path. For each file member it checks the parent of the resolved path. In a practice copy of ch08/start, change service to ../broken_service.py.

Run check-start in that copy. Although the file exists one level up, inspection rejects it. Restore server.py and check again. You can repeat this test before any files are copied or any child process starts.

Draw three boxes for the terminal's working directory, the directory containing the manifest and the directory containing the Python interpreter. Write server.py inside each box. Which box gives you the path to a real service?

Imagine carrying team-kit to a new project. The directory containing the interpreter might stay exactly where it was. The relationship between the manifest and its service stays the same too. That second relationship gives the loader a reliable way to find the file after the move.

From the lab root run `python` to get the Python prompt. Make Python follow two of the names itself.

```python
from pathlib import Path
import tomllib
package = Path("team-kit").resolve()
manifest = tomllib.loads((package / "plugin.toml").read_text())
print(package / manifest["skill"])
print(package / manifest["service"])
print((package / manifest["skill"]).read_text().splitlines()[0])
```

Compare the ends of the paths. They should identify different members of the same directory. The last line reads the first line of skill text.

If reading the manifest fails, enter `print(Path.cwd())` and look for team-kit directly inside the directory it prints. Both ch08 and ch08/start exist, but only the second directly contains the source package. Enter `exit()` to return to your shell before changing directory. Python will try to interpret a shell command typed at its prompt as Python source.

In a disposable copy, add a sentence of team advice at the end of review.md and read the whole file again. Inspection still succeeds. Jo would now read a different instruction under the same filename.

Consider which version you would put in the manifest if you sent her this change. Version is a label stored with the declaration. This host has no updater to fetch a new copy or reconcile two versions of the advice.

## 8.2 Install the files, then enable the entries

Open lab.py in your working ch08/start and find the branch for installation. Follow source to team-kit and target to .installed/team-kit. Installation makes a copy of the manifest, the skill and the service.

An edit to the source tomorrow will leave today's installed copy intact. At the shell run `python lab.py`. At the assistant's prompt enter these commands one at a time.

```text
/plugins inspect
/plugins install team-kit
/skills
```

Look for the original skill in the last answer. What would it mean if the new review skill already appeared here?

Jo hasn't approved anything that should change this session. If installation reports that the target exists, inspect the copy a previous run left in .installed/team-kit before continuing. You can use a fresh practice copy for a clean installation.

Enter `/quit`. In edualc/plugin.py find the unfinished enable function. It takes the installed directory, the current registry and a function called connect. The registry is a dictionary.

Its keys distinguish types of entry, so the name skill:review leads to text while hook:require-title leads to a callable. Look up connect in lab.py. It starts the service file with the current interpreter and passes the argument team. The plugin module can ask this function for a connection without having to import the SDK itself. That also gives your tests a place to substitute a connection that counts how often it was opened.

Start by identifying all three keys you'll need, including tool:rules. Compare them with the ones already in the registry.

If even one is occupied, raise an error before changing the dictionary. This check works for the lab because one command finishes before the next can begin. With two commands running at once both could see an empty slot before either had written its value.

Read the skill text from the installed package and prepare the title check. The check takes the original string, strips whitespace from both ends and asks whether any characters remain. Use a separate Python prompt to predict and then try `bool("   ")` and `bool("   ".strip())`.

Try an empty string, then a title with spaces around it, then one with a space between two words. The caller needs a decision. It keeps the original title for the card. A title such as “Update home page” should survive with its internal spaces intact.

Now register the skill and the check. Open the connection only after those entries are in place.

Ask the service to list its tools, find rules in the result and store the live service under tool:rules. What should happen to the first two entries if the child exits before it answers? Try writing the end of the function before you uncover Listing 8.2.

```listing id=8.2 file=ch08/end/edualc/plugin.py region=enable
```

Read the line immediately after each dictionary insertion. It records how to take that particular key back out. Make the sequence visible with four slips of paper. Start with the original skill on the desk.

Put the new skill beside it and write “remove the new skill” on a pad. Lay down the title check and write a second instruction. If the service fails now, read the pad from the bottom up. The original skill has no instruction on the pad. Jo could already use it before the attempt, and she'll still want it afterward.

In Python the pad is a cleanup stack. Give its callback method the operation and the key separately, as in `undo.callback(registry.pop, key)`. The stack can call the operation later with that argument.

If you write `registry.pop(key)` inside the call to callback, Python evaluates it immediately. A skill you just inserted will vanish before the connection has even opened. If you see that symptom, temporarily print the keys between the first insertion and the second. Remove the print once you've checked when the key disappears.

Run `python lab.py` again. Enter `/plugins enable team-kit`. Read the service and hook in the displayed declaration and enter `yes`.

Approval applies to this activation. Any other answer returns you to the prompt with the old registry. A new lab process will start its own registry even if the installed files are still present.

Try `/skills`, then `/mcp list`, then `/probe`. The first lets you find the new skill beside the old one. The second lets you see the tool the host discovered over the protocol.

The third hands the hook an empty title. A hook that accepted every string could have the right name and still fail that last test. Finally enter `/rules Docs` and compare the returned conditions with the table you opened earlier.

Why wait until enable has returned to query Docs? A dictionary can hold a service object after its child process has closed. For example, an implementation could open a connection inside a local context block, put the service in the dictionary and leave the block immediately.

You could still list the name in the registry. Only the query tests whether the connection survived long enough to answer. Enter `/quit` to return to the shell in ch08/start.

## 8.3 Recover from a half-finished activation

A service file can pass inspection and copy successfully, then exit as soon as Python runs it. Suppose you've added two entries by then. Jo sees a review skill and a title check, but she can't look up the starting conditions.

If she immediately tries enabling the same package again, she'll run into the names left over from the first attempt. An **activation transaction** treats those additions as one operation. Either the host keeps the complete set, or it undoes the changes made during that attempt.

```figure id=8.2 src=rollback
Read backward from a failed handshake. Which entries had the host already added?
```

In Listing 8.2, AsyncExitStack owns the cleanup instructions. It runs them in reverse order as control leaves the async with block, including when an exception takes Python out of it. When the stack enters a connection's asynchronous context, it takes responsibility for leaving that context after successful entry.

The host doesn't need to work out which process number to stop. On success, pop_all transfers the pending work into a handle that enable returns. The caller keeps that handle until it disables the plugin or exits. If you returned only the service object without transferring the stack, the cleanup would happen on the way out of enable.

Try the failed handshake in Figure 8.2 in a copy you can keep as evidence. At the shell run `python lab.py sandbox plugin`, record the directory it prints and change into it. Start lab.py there with the absolute interpreter path you saved.

If the path includes spaces, put quotes around it. Install and enable team-kit, approve it and check that both skills appear. Enter `/plugins disable team-kit` followed by `/skills`. You now have the original skill in memory and a complete installation still on disk.

Leave this assistant running. In your file manager, copy broken_service.py from the new project root into .installed/team-kit and name the copy broken.py.

In the installed plugin.toml change only service to broken.py. Keep the skill and hook declarations intact so the host reaches the connection attempt after it registers them. Back at the same prompt, enter `/plugins enable team-kit`, check which filename is displayed and answer `yes`.

This service exits before it finishes the handshake. After the error, enter `/skills` and `/mcp list` at the prompt you already have. Check for the original skill and the absence of the new skill and tool.

Starting a new assistant would give you an equally tidy registry even if the old process had leaked an entry. Record what the process that experienced the failure kept. Enter `/plugins remove team-kit`, reinstall from the unedited source directory, approve activation and ask for Docs again.

Move the failure on your drawing. First, imagine someone removed review.md from the installed package. Inspection would fail before the first dictionary insertion. Which entries would the stack have to remove?

Next, suppose the connection opens and tool discovery succeeds, but the service advertises no tool called rules. Now the host has an open connection as well as two registered names. It should give back the connection before it removes those names. When a short error message leaves several explanations open, identify the last operation you saw succeed. What resources had the host acquired by that point?

Look up the finally block in lab.py. A user can quit after a successful query without typing the disable command. Find the operation shared by this exit path and manual disable.

The manual branch also sets handle to None. Trace what would happen if a closed handle stayed in that variable. On the next enable command the host would see an occupied handle and pass over the branch that starts a service.

Keep a four-line record from the broken copy. Write the names you saw before the attempt, the service filename shown when you approved it, the names you found afterward in that same process and the first successful query after repair. The healthy and broken manifests both say team-kit. The filename on your second line distinguishes a successful repair from a run in which you accidentally approved the healthy service twice.

If the host accepted your broken package, check which manifest you edited. Some file managers hide directories beginning with a dot. Use pathlib in a separate Python prompt to list the project directory if .installed is hidden.

If inspection says invalid member, check that the service field matches the copied filename. You haven't reached the handshake yet. If a name is already registered, check whether you disabled the earlier instance. Those two failures exercise different lines of code.

For a harder test, prepopulate only hook:require-title. Give that older hook a recognizable response to a chosen title. Predict how many times connect should be called, which skill names should remain and what response the hook should give after the failed attempt.

Wrap connect in a function that counts calls. Even if the dictionary looks right afterward, the count can reveal an unnecessary service launch before the collision check. Repeat with the skill key occupied instead.

## 8.4 Move the package and remove it again

Enter `/quit`, return to your original ch08/start and run `python lab.py sandbox plugin` again. Go to the newly printed directory and launch its lab.py with your saved interpreter. Enter `/status`.

Look for the module under the new root's edualc directory and the package under team-kit beside it. The interpreter can live elsewhere. It supplies the SDK, while this new root supplies the module and the package. If the paths still lead to the first project, a successful lookup there won't tell Jo whether the move worked.

Enter `/remember keep`, then `/memory` to read your entry back. Install the package, approve activation and ask for Docs. Recall the two questions from Chapter 7. Does the service recognize the project, and what conditions does it have on file?

Docs is present with an empty list. The client validates the reply and gives you the empty tuple (). A misspelled project can also have an empty conditions list in the raw reply, but it lacks the same found value. Put the query beside the tool list from this session. Which result contains evidence about the project itself?

```figure id=8.3 src=remove
Follow disable and remove. At which step would the host need to delete the user's memory?
```

Enter `/plugins disable team-kit`. Check the skills and tools before you enter `/plugins remove team-kit`. The installed directory should now disappear. Enter `/memory` again.

The line you saved is still there. Check that the installed copy is gone. Find the source and the user's memory, then trace the removal in Figure 8.3. The remove command owns just the installed directory. Deleting the whole project would take the user's own writing with it.

Suppose Jo needs the review skill next week. Install team-kit once more and ask to enable it. The previous approval covered an earlier service file and connection. This new installation needs its own approval even if the version label matches.

Type `no`, then inspect the skills. Finding the new skill now would tell you your implementation changed the registry before the decision. With the plugin inactive, enter `/plugins remove team-kit` and `/quit`. Keep the path to this temporary directory.

Back in your own ch08/start run `python lab.py test all`. The test uses a temporary installation. Compare the lines with the recording below.

Find the two skills together, the rejected empty title, the empty Docs conditions and the user's saved word after removal. If one differs, go back to the command that exercises that entry. Once your implementation passes, use `python lab.py save-part` to save your module for assembly.

```output trace=install.json
```

Give Jo a way to verify the result after the assistant has closed. In the temporary directory where you removed the plugin, start Python. Read memory.txt, check whether the particular directory .installed/team-kit exists and open the source manifest. You can make each observation separately.

```python
from pathlib import Path
print(Path("memory.txt").read_text())
print(Path(".installed/team-kit").exists())
print(Path("team-kit/plugin.toml").read_text())
```

The first result should be the memory you entered. The second should be false. The third should still show the declaration.

An empty .installed parent may remain because another package could use it in the future. Checking all three paths would catch an implementation that deletes the source by mistake and leaves the installed copy in place. Use `exit()` to return to the shell.

To repeat the handoff from scratch, keep this directory for comparison and make a new temporary root from ch08/start. Copying an installed package by hand would skip inspection and installation. Check whether the new root already contains a memory file, then enter a different word for this run. If last week's word comes back after removal, check which terminal and project you used before investigating whether the assistant lost your latest entry.

“Yesterday I added a sentence to the review instructions. Why am I still seeing the old version?” Before Jo removes anything, have her look for the sentence in the source and installed versions of review.md. If only the source has it, revisit what was copied.

If both files have it, ask when the session last enabled the plugin. The registry holds a string read at activation time. Disabling and enabling again reads the installed text afresh.

Close the book and use just the manifest to install the package in a fresh copy, query the known project with no conditions and uninstall. Leave Jo the package's source path, the names before and after activation, one actual rules result and the memory value after removal. For a further test put an older tool under tool:rules before you try to enable the package.

Call that older tool after the attempt. Its recognizable result will tell you whether the original object survived under its name. Next you'll give two developers separate working directories so that changes to one project can survive another developer's work.
