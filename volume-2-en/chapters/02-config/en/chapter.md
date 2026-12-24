## 2.1 Remember a project between runs

Yesterday you asked for the Web team's report. Today you open the same exercise and have to tell it which team you want again. Where could you leave the name so that tomorrow's shift starts with the right list?

Keep the work you saved in `my-build/ch01`. Exit the Chapter 1 assistant and open a system terminal at the root of the extracted companion ZIP, the directory containing `ch02`. If you're starting here, use the same directory. With the Python 3.12 interpreter you use for the companion, run these commands. The examples call that interpreter `python`.

```sh
cd ch02/start
python lab.py check-start
```

Read the absolute path beside the Python version. Open that directory in your editor. This exercise starts from its own task table.

If you finished Web's T5 yesterday, that change belonged to a demonstration copy. Here T5 is open again and T8 still depends on it. Leave yesterday's target, settings and logs in place.

Open `project.py`. Two functions are ready for you. The first, `read`, uses Python's standard library to turn a settings file into a dictionary. The second, `validate`, checks a name against three registered projects.

Find `choose_project` and replace its placeholder with the body of Listing 2.1. Keep the function definition just once. Read the last line first. Where will the name come from if the file is missing?

```listing id=2.1 file=ch02/end/project.py region=choose_project
```

Save your change. If a run says `Complete choose_project in section 2.1`, Python reached the placeholder. Check that you replaced the line starting with `raise NotImplementedError` in the copy of `project.py` identified by the directory check, then save it.

In the terminal run `python lab.py demo 2.1`. At the `Project [Web/API/Docs]:` prompt type `Web` and press Enter. Run the command again.

You get the same question, even though the first run gave you the right card. Each command started a separate Python process. The string returned from the first call to `input` disappeared when that process finished.

Type `Web` again and press Enter. Wait for the system prompt. In your editor, create a plain text file named `project.toml` beside `project.py`. Give it this one line and save it.

```toml
project = "Web"
```

TOML is a text format for settings. The name on the left identifies a setting, and the quotes on the right enclose its text value. Run the same demo again. The prompt should disappear while T5 Export report stays on the ready list.

Change just the value to `"Wbe"`, save the file and run `python lab.py demo 2.1` again. This time the program reads the string and stops when it checks the registered names. Restore `"Web"` and run again. Now remove both quotes and retry.

A bare word here fails while Python is reading TOML, before it has a project name to check. Put the quotes back.

### Find the file and the field

If you still get the prompt, place your terminal beside your editor. Run each of these lines as a separate system command.

```sh
python lab.py check-start
python lab.py demo 2.1
```

The first line identifies the running exercise. Compare that directory with the one containing the file you saved. An edit in `ch02/end` can't change what a program in `ch02/start` reads.

The second command uses your function. Its `root` parameter holds the directory supplied by the caller. The expression `root / "project.toml"` builds the path within that directory.

The two files with similar names have different jobs. Change the Python file to change how the choice works. Change the TOML file to make a different choice.

Follow the two checks in Listing 2.1. Can Python find a file at that path? If so, can it find the key it needs inside the dictionary?

Give the second check a chance to fail. Keep the value and quotes exactly as they are, change the key from `project` to `team`, save, and run the demo. Which part of the file did the program manage to read?

A message containing `Missing project` directs you to the key on the left. A message containing `Unknown project` directs you to the value on the right. A silent return to the prompt would conceal a mistake in a file you intended to use.

Restore the key and try `Docs`. This registered project has no cards. Its ready list says `EMPTY`, and the program exits normally.

Think what would happen if a mistyped project could produce that same report. The person who typed `Wbe` could walk away convinced there was no Web work today. Check both cases before returning the file to `project = "Web"`.

For another way to check your implementation, open `test_project.py` and find `test_projects`. The test creates a temporary directory and supplies that directory as `root`. Your function has to work there too. A function that always opens the file on your desktop might appear to pass every manual Web query while ignoring every file the test gives it. When a saved change appears to have no effect, trace the supplied directory all the way to the file that `read` opens.

## 2.2 Choose between user, project and command-line settings

You usually work on Docs. This week you're helping Web. Today someone calls for an API report.

If you put all three choices in the same file, somebody will have to remember which name to put back after the call. Try giving each choice its own lifetime. Before starting, predict which one will disappear as soon as you exit.

Inside the existing `user` directory in `ch02/start`, create `user.toml` containing `project = "Docs"`. This directory stands in for the exercise user's personal settings. Temporarily rename the previous section's `project.toml` to `project.bak`.

From the system terminal in `start`, run `python -m edualc --learn`. This opens the practice assistant and prints a ready list. At its `>` prompt enter `/config show`.

Read the values beside `project` and `source`. The source names the setting that supplied the project. With only the user file available, the assistant opens Docs and reports an empty list.

Enter `/exit` to return to the terminal. Rename the backup to `project.toml`, then start the assistant again with the same command. Before asking for the source, look at the ready card.

Which of your files names its team? Check with `/config show` and exit. For the third run, use `python -m edualc --learn --project API`.

Predict which card will appear and check the source. In Figure 2.1, cover the top row. Which choices will still be available to tomorrow's shift if it starts the assistant with no argument?

```figure id=2.1 src=layers
Read down to the first available project name. Which row disappears when this process exits?
```

**Configuration precedence** is the order the program uses when several sources provide a setting. A command-line argument belongs to one launch. The project file stays with this exercise directory. The user file supplies a default when the project file is absent.

The assistant's configuration display selects the project and permission fields it can show. You can diagnose the choice without dumping the contents of either file. Exit and launch again without the argument. Check where Web came from.

### Keep enough evidence to repeat the query

Make a short record of the three launches. Give each row four entries describing the launch argument, effective project, reported source and first ready card. Record an empty list exactly as it appeared.

Now you can distinguish choosing the right team from finding the right card within it. An ID alone would be ambiguous here. Both Web and API have a T8, and their titles and dependencies differ.

Enter `/exit` to leave the Web session. Repeat the temporary API lookup from your system terminal. Once the assistant opens, type the two slash commands there.

```sh
python -m edualc --learn --project API
```

```text
/config show
/exit
```

Open the two TOML files and check their original lines. You should still find Docs in one and Web in the other. In `project.py`, follow `resolve` from the calls that read the two dictionaries to the branch that chooses the name and its source.

Does any line on that path open a file for writing? Returning a name gives this running assistant a choice to use. Persisting that choice would take another operation.

Give the duty engineer a one-time report for the empty project, keeping tomorrow's Web default intact. Close the editor. Write the launch command yourself, check the reported source inside the assistant, then exit and remove the temporary argument. Compare the two results.

An empty list for a registered team is evidence of a successful query. What evidence would you get if the highest-priority choice itself were invalid? With both files valid, try this in the terminal.

```sh
python -m edualc --learn --project Wbe
```

The command ends before you reach the assistant prompt. Fix the argument in the command that supplied it. Falling back silently to Web could give someone a perfectly plausible list for the wrong team. Record the failed launch, then run without the argument and record the successful one. Omitting a choice and supplying an invalid choice have different consequences.

Keep a copy of the original project line. Remove just its closing quote, save the file and launch with the valid API argument. Why should a damaged lower-priority file matter? The assistant reads those files before selecting a project because they can also carry permission settings.

It can't extract settings from a file it can't parse. Restore the quote and repeat the API command. In the first failure the program could read its files and rejected a name. In the second it never reached that choice.

Finish with a fresh launch without an argument, check Web and enter `/exit`. The assistant reads its settings at startup. Restart it to pick up later edits. Switching back to an old assistant window would show you the values it read earlier.

## 2.3 Let a project narrow permission

A caller can change the team for one report. Should a project file somebody handed you also be able to give itself permission to write to your disk? Leave the project lines alone and add `permission = "read"` on a new line in `user/user.toml`. In `project.toml`, add `permission = "write"`.

Save both files and launch the assistant again with `python -m edualc --learn`. Enter `/permissions`. Read the three values in order. The user sets a ceiling, the project requests a scope, and the effective value tells you what this session allows.

```figure id=2.2 src=rights
Which combination allows a note to be created? Trace the effect of changing just the project setting.
```

Use Figure 2.2 to predict what will happen if you enter `/propose` followed by `/approve`. Try it and inspect the exercise directory. Web can win the choice of team while its request to write fails.

The **permission intersection** contains the actions both sides allow. With either side set to read, creating a note falls outside that shared set. With both set to write, the assistant can propose a specific change and wait for your decision.

Exit, change the user setting from read to write and restart. Enter `/propose`, inspect the proposed filename and project, then enter `/approve`. Open `practice-note.txt` beside `project.py` and check its contents against that proposal. The exercise creates a file at this fixed location.

If the name already exists it reports the collision. Restore the user's read setting and restart before checking the effective permission again. Your editor can still edit these files. The limits you've just observed apply to actions taken through the exercise assistant.

### Change one side and locate the check that stops the write

Before the next experiment, look for `practice-note.txt`. Move the note you just made into a backup directory of your own and record whether the original path is now empty. Keep that backup until the end. Seeing a note after approving something tells you little if the note was already there before you started.

Keep Web as the project. Set the user permission to write and the project permission to read. Which side has narrowed the scope this time? Exit and restart the assistant, then enter these lines in order. After the first, predict whether the third will change anything on disk.

```text
/permissions
/propose
/approve
```

The `user` and `project` fields identify each side's choice. The `effective` field describes what the session can do. Here the proposal reports `Read only`, so there is no pending action for the approval command to execute.

If the effective setting still says write, check which files you changed and which directory this assistant started from. Restart before trying again. Sending another approval cannot create the missing proposal.

Change only the project's permission to write and restart. Enter `/approve` immediately and check that the note is still absent. Next enter `/propose` and stop. Look at the directory again.

Say which file the program intends to create and what project name you expect to find inside it. Now approve and open the note. Your three observations distinguish permission to propose a write, an actual pending proposal and a completed write. Only the final step put the project name on disk.

Leave both settings alone and make another proposal for the same name. Before approving, read the existing note. Approve, read the response and reopen the file. The assistant opens the path in exclusive creation mode.

An existing file makes that operation fail, preserving its contents. Granting broader permission would do nothing to free the occupied name. To repeat a first creation, move the note to a separate backup location, then make a fresh proposal before approving.

Two defaults matter when a line is missing. Keep Docs in the user file but temporarily remove its permission line. Leave the project requesting write. The user hasn't granted write, so the ceiling defaults to read.

Could a command-line choice of API change that ceiling? Launch once with the argument and compare the project source with the effective permission. Restore the user's write setting, temporarily remove the project's permission line and restart. A project without a permission line inherits the user's scope.

That can give a different result from explicitly requesting read. If a shared practice project should always run read-only, make that request explicit.

End the session before restoring the files. Set the user back to read, the project request to write and the project name to Web. Move the first backed-up note back into place, setting aside any newer note under a different name first.

Restart and use `/config show` and `/permissions`. Point to the field that determines whose cards you'll see, then to the field that limits what you can do with the note. Keep this session open for the next observation.

## 2.4 Compare a script, a replay and a new model request

You created a real file. Who chose that action? At the assistant prompt enter `/status`. Read `source` and `model_calls`.

A local script can create a file while the model call count stays at zero. Exit to the system terminal in `ch02/start`. Run `python lab.py replay`, then `python lab.py replay "ready API"`. The first command reads the stored Web query from `sample.json`.

The second command stops with `Replay mismatch: no matching input` because you changed the project name. The recording below shows the first command.

```output trace=replay.json
```

This teaching sample contains a task lookup. Its historical model usage is marked unknown and its output contains no model response. To look at a response a model gave, run `python lab.py replay history`.

An earlier TaskFlow exercise asked why two tasks matched a login search. Its recorded deepseek-flash response used 34 input tokens and 42 output tokens. A token is a unit of text the model processes.

Playing that response now adds zero calls. Find the row in Figure 2.3 that could tell you which tool a model chooses for a *new* question. What evidence would you keep from that run?

```figure id=2.3 src=modes
Which mode can produce a new model decision? Which two can you run offline?
```

### Compare three answers that appear in the same terminal

Copy a short line from the assistant list, the teaching sample and the historical reply. Could you date any of them just by reading a convincing English sentence? Include each source line and try again. The script can use today's local tasks and settings.

The teaching sample reproduces the output saved for one input. The model reply belongs to the request identified by the recording. All three can appear on your screen today.

Change `project.toml` to select API, leaving its permission line alone. Start the assistant normally, record the ready list and the source of the selected project, then exit. With the file still selecting API, run both commands in the system terminal.

```sh
python lab.py replay "ready Web"
python lab.py replay "ready API"
```

If you expected the second command to work, open `sample.json` and look at `input` and `output`. Find the replay branch in `lab.py`. It compares your text with the stored input before displaying the output. It never consults the project the assistant chose a moment ago.

Restore Web in `project.toml` and save it. Restart with `python -m edualc --learn`, check the source with `/config show` and enter `/exit`. Repeat the same two replay commands. Which observation changed with the project file? Which could you reproduce precisely because the file was irrelevant?

Suppose a colleague asks how much that demonstration cost. Separate today's playback from the earlier request. A gateway forwards a request to a model service. Did the local player contact one this time?

The recorded request may tell you how many tokens the model used then. A token count alone doesn't give you a price or a bill. Leave a missing amount marked unknown so the next reader can distinguish missing billing information from an actual charge of zero.

### Follow one recorded tool request

In your system terminal, go up two directories from `ch02/start` with `cd ../..`. You should now see `model_lab.py` and `tool-call.json`. Run this command to open a different recording. Cover the last few lines and predict which participant can supply the contents of a line of Python.

```sh
python model_lab.py history
```

Find the recording time and the new call count on the first line. On the next line, the model selected a tool named `read_line` and supplied a parameter named `key` with the value `line`. The local tool returned the whole file, including its module description. Find `def search(tasks, query)` and the loop below it in that result.

Open `tool-call.json` at the repository root. Find `tool_call_id` in the result and match it to the earlier request's `id`. Copy the requested action and the returned code into separate columns.

You can now attribute one choice to the model and one result to the tool. This record ends at their handoff. Whether the search was later repaired would require more evidence.

You can skip the next section and go straight to “Hand the exercise to the next shift.” Stay in the repository root either way.

### Inspect what a request would send {advanced}

Stay in the repository root and run `python model_lab.py check`. It prints three candidate requests for planning, the command-line view and the board view. Look for the task rows and the tools each request would offer. The program uses prepared exercise data.

It can show you those requests without sending them. If it ends with `Check .env`, the model or budget settings aren't ready and the check exits with a failure status. You can complete the chapter offline. Chapter 12 returns to gateway setup for readers with permission to use one, after you've learned how to spot a missing waiting column in a proposed board.

### Hand the exercise to the next shift

From the repository root run `cd ch02/start`. A colleague says, “I picked API yesterday. Today I see Web. I approved a note and there's no new file.” Before changing anything, write down two pieces of evidence to ask for and one possible cause each could rule out. Ask only for the fields relevant to the report.

The launch command and `/config show` distinguish yesterday's one-time argument from a saved project choice. If today's source names the project file, check its project line first. For the note, look at `/permissions` and ask what the proposal said before approval. When both sides permit writing, an existing file can still occupy the destination. The permission fields, proposal response and presence of the target let you narrow the problem without asking for the entire configuration.

**Try it with the book closed.** Complete the two exercises below as one assignment. Before you start, record the contents of any existing practice note and the values you will restore. The companion solutions demonstrate how the settings resolve. Use the assistant and the note itself to check what happened on disk.

After both exercises, exit and run `python lab.py test all` from this same `start`. Once it passes, run `python lab.py save-part` to keep your project selection function for later chapters.
