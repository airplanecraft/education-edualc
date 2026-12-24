## 13.1 How a command finds the assistant

Hand the terminal to someone who has a task directory of their own. They want to open a terminal there, type `edualc`, and start working on the task. How would they do that with the assistant you built?

You know which directory contains the source and which function starts the session loop. Your reader needs an installable file and a way to tell whether the command they launched came from that file. You can play both roles on one machine by giving the builder and the reader separate Python environments.

Start at the root of the companion repository. Use the Python 3.12 interpreter you checked in Chapter 1. On Windows, if you identified it as `py -3.12`, substitute that for the initial `python` until you create the virtual environments. These first commands run beside the source. You can try all of them offline without a model or a key.

```sh
cd ch13/start
python lab.py check-start
python -m edualc --help
python -m edualc --version
```

Find `--learn` and `--live` in the help text. The first selects a learning session, which is also the default when you omit it. The second changes where proposals come from during a session.

Asking for help or a version exits before any model request. The following recording comes from the source directory. Later you will repeat the version check from a directory that has no copy of the assistant source.

```output trace=version.json
```

When you type `python -m edualc --help`, Python locates the package named edualc and runs its `__main__.py`. The module can read a list called `sys.argv`. Position zero holds the path to the module file in this run. The installed command has an **entry point**, the function its launcher calls. Here it calls `main` in `edualc.__main__`.

The entries after position zero are the program's arguments. You can see the distinction without writing a file. Here the short program inside quotes asks Python to display just the portion of the list that contains your inputs.

```sh
python -c "import sys; print(sys.argv[1:])" T8 T3
python -c "import sys; print(sys.argv[1:])"
```

The first call supplies two tasks, T8 followed by T3. The second supplies an empty list. Taking the slice `[1:]` works in both cases. Looking up position `[1]` directly requires an element at that position.

Someone will make that mistake in the report tool later. Write down two acceptance examples before you see the implementation. Given T8 and T3, the report should print T8. Given no tasks, it should print EMPTY.

In Listing 13.1, `parse_args()` reads the command-line arguments by default. Follow the branch for a one-time command such as a version query. Then follow the branch that starts a session and looks for exercise instructions in the working directory. Whether Python starts the module directly or an installed launcher calls its `main()` function, those decisions belong to the same function.

```listing id=13.1 file=ch13/end/edualc/__main__.py region=entry
```

Open `pyproject.toml` in the chapter starting directory. Read these two lines as a mapping. On the left is the name a reader types.

On the right, the part before the colon names a module and the part after it names a callable in that module. The configuration registers the mapping. Installation creates the actual command file.

```toml
[project.scripts]
edualc = "edualc.__main__:main"
```

Figure 13.1 shows three places to look when startup fails. Suppose the source version command succeeds and typing the bare command gives a command-not-found error. You have already seen the module handle a version query. Look in the installation environment's command directory before editing the session loop.

```figure id=13.1 src=entry
Follow the command name to a function, then select the exercise by working directory.
```

### See what reaches Python

At the chapter starting directory, repeat the argument experiment with a small change. First type the two IDs separately. Then place one pair of quotes around both IDs, enclosing the space. Before running either command, write down how many items you expect Python to receive in each case.

```sh
python -c "import sys; print(len(sys.argv[1:]), sys.argv[1:])" T8 T3
python -c "import sys; print(len(sys.argv[1:]), sys.argv[1:])" "T8 T3"
```

In the second call the first task contains a space. The shell used your quotes to group the characters before Python received them. Both calls show the same letters and digits on the screen, yet the resulting lists have different lengths. When reporting a failing example, include the complete invocation with its quotes. Someone trying to reproduce a report that says only “I supplied two IDs” might exercise a different branch.

Find the question argument in the help text. An English question might contain a dozen words. How would you supply that whole question in one position?

Replace the IDs in the printing experiment with a question and try it until the length is one. You can check the grouping locally. Return to the argument handling in the listing and identify which part of interpreting your question was complete before the function started.

Now keep the interpreter fixed and change your location. Run the next command in the chapter starting directory and then again inside demo. The path tells you where Python is looking. The Boolean tells you whether it sees an exercise description at that location.

```sh
python -c "import os; print(os.getcwd(), os.path.isfile('exercise.txt'))"
```

A reader exploring the interactive commands in the morning may return in the afternoon with a report assignment. For the first visit a general learning session makes sense. For the second, the assistant needs to know which file the assignment allows it to change.

The current directory supplies that context. If you expected the report exercise but got the general session, compare the displayed path with demo. You could be one level above it or already inside work.

Return to the directory containing the build configuration. There are now three distinct questions you can ask a colleague about startup. Which executable did the shell find?

Which package did its interpreter import? Which directory and arguments did the function see? Ask for the last output they observed. That will tell you whether to request the command path, the imported file path, or the location of the exercise.

## 13.2 Install the deliverable in a second environment

Imagine installing a package while standing in its source directory, then running `python -c "import edualc"` there. The interpreter can find the nearby source even if the installed package is missing a file. A reader who receives your distribution has no such directory. Separate the tools that make the package from the interpreter that will use it.

Create both environments in `ch13/start`. A virtual environment gives you a dedicated interpreter entry point and a location for third-party packages. Both environments draw on the same base Python installation. Each has its own installed packages. You can leave both environments inactive and specify the desired interpreter by path in each command.

```sh
python -m venv build-env
python -m venv run-env
```

If creation fails, run `python -m venv --help` and follow Chapter 1 to supply the venv component for this interpreter. If the environment directory exists but pip seems missing, run its interpreter with `-m pip --version` and read that error. A bare pip found in a different terminal could operate on a different environment. In Figure 13.2 only the wheel crosses from the build environment to the installation environment.

```figure id=13.2 src=environments
The build environment makes a wheel. The installation environment receives that file.
```

A **wheel** is an archive with installation metadata and a filename ending in `.whl`. To make one here, the build frontend calls the flit_core packaging backend. The supplied wheelhouse directory contains both tools and their dependencies.

Choose the commands for your platform. The pip option `--no-index` disables index lookups. The build option `--no-isolation` tells the build to use the tools you just installed.

**macOS or Linux, from the chapter starting directory**

```sh
builder=./build-env/bin/python
req=build-requirements.txt
"$builder" -m pip install --no-index --find-links wheelhouse -r "$req"
./build-env/bin/python -m build --wheel --no-isolation
./build-env/bin/python -m zipfile -l dist/edualc-1.0.0-py3-none-any.whl
```

**Windows PowerShell, from the chapter starting directory**

```powershell
$opts = @("--no-index", "--find-links", "wheelhouse")
.\build-env\Scripts\python.exe -m pip install @opts -r build-requirements.txt
.\build-env\Scripts\python.exe -m build --wheel --no-isolation
.\build-env\Scripts\python.exe -m zipfile -l dist/edualc-1.0.0-py3-none-any.whl
```

Inspect the archive listing before installing anything. Look for Python files under `edualc/` and the package resources needed by the exercise. Find the metadata directory ending in `.dist-info/`, which holds the entry point registration.

Then check for things that should stay on the builder's machine. A personal .env file, a learner's report, run records, external tests, and virtual environments do not belong in the assistant wheel. If you see them, inspect the packaging inputs before proceeding. The companion repository distributes the grader separately.

Select run-env explicitly. Give pip the actual wheel you just inspected as its final argument. If missing build dependencies have led you to use the supplied release instead, use its real path and leave the source build marked as unverified.

```sh
wheel="dist/edualc-1.0.0-py3-none-any.whl"
./run-env/bin/python -m pip install --no-index "$wheel"
```

```powershell
$wheel = ".\dist\edualc-1.0.0-py3-none-any.whl"
.\run-env\Scripts\python.exe -m pip install --no-index "$wheel"
```

### Start from the release for an installation-only exercise

You can take the Chapter 14 assignment with a release wheel already in hand. Locate releases in the companion repository root. Obtain the wheel and SHA256SUMS together.

The final directory at the same root contains the finished project's source for reference. For this route your input is the file in releases. Starting at the repository root, create a fresh runtime environment as follows. If you already built and installed the wheel above, keep your environment and read through this alternative.

```sh
cd ch13/start
python -m venv run-env
python lab.py digest
```

Open SHA256SUMS in releases two levels up. Find the line with exactly the same filename and compare the entire hexadecimal digest with the value printed by the helper. A matching prefix or suffix is insufficient. If the values differ, keep the files and check the release edition and filename. Writing your computed value back into the supplied manifest would discard the independent comparison.

```sh
wheel="../../releases/edualc-1.0.0-py3-none-any.whl"
./run-env/bin/python -m pip install --no-index "$wheel"
```

```powershell
$wheel = "..\..\releases\edualc-1.0.0-py3-none-any.whl"
.\run-env\Scripts\python.exe -m pip install --no-index "$wheel"
```

After installation, continue below. When exporting the record, answer the second prompt with the releases path you used. A dist path would refer to an artifact you never built. Conversely, if you built your own wheel, keep the digest of that particular build. The two routes can produce archives with identical filenames without producing identical bytes.

### Read the command registration inside the archive

Stay in the chapter starting directory and note the path to the wheel you installed. Start an interactive Python interpreter. Enter the following read-only program line by line, including the blank line that ends the indented block. Exit the interpreter afterward. Reading the archive in place keeps its contents separate from the source files.

```python
from pathlib import Path
from zipfile import ZipFile
archive = Path(input("Wheel path: ").strip())
with ZipFile(archive) as z:
    name = next(n for n in z.namelist() if n.endswith("/entry_points.txt"))
    print(z.read(name).decode())

```

Write down the command and function names printed from the archive. Match each with its side of the build configuration. Now look for the installed launcher in the archive listing.

The destination-specific launcher need not appear there. The registration gives the installer enough information to generate it where the package lands. A pure Python distribution can therefore be built before anyone knows the absolute path of the reader's interpreter.

Suppose you edit the help description in the source tree and the installed command still displays the old wording. Draw the edited source on one side of a page and the last wheel and installed copy on the other. Only the source has changed. To deliver the edit, build again, inspect the new archive, and install it in a clean environment. Keep the old and new records so you can distinguish a change missing from a package from a reader launching an older installation.

You can practice the diagnosis without editing the entry point. A colleague sees a new option in the editor but the terminal rejects it. Ask for the imported file path and compare it with the installation record. Resolve any difference in environment first. If the paths agree, locate the archive named in the record and inspect the entry point source inside it.

### Export an installation record for the next chapter

The pip log says it accepted a package named edualc. Chapter 14 needs a specific command to launch and the actual wheel you chose. An **installation record** connects that command to the installed package and the wheel it came from. Run the recorder in ch13/start.

```sh
python lab.py export-install
```

Stay in ch13/start and answer the prompts in order. Enter relative paths without quotes. Choose one row by operating system for the first prompt and one by installation route for the second. The recorder resolves both into absolute paths.

| Prompt and installation route | Input |
|---|---|
| First prompt, macOS or Linux | `run-env/bin/python` |
| First prompt, Windows | `run-env\Scripts\python.exe` |
| Second prompt, local build | `dist/edualc-1.0.0-py3-none-any.whl` |
| Second prompt, companion release | `../../releases/edualc-1.0.0-py3-none-any.whl` |

From a temporary directory the recorder uses your chosen interpreter to import edualc. It reads the installation metadata, locates the command directory, and launches that command to check its version. It also computes the wheel's SHA-256 digest and compares it with the source digest saved by the installer. Changing a byte in a wheel with the same name breaks that comparison. To establish where the file originally came from, check how you obtained the release and its accompanying manifest.

Save both absolute paths printed at the end. The first identifies the local install-record.json and the second identifies the command. Open the record in a text editor and compare the module, command, and wheel fields.

The first two should lead into run-env and the last to the archive you selected. Keep the environment and wheel in place. The next chapter recomputes the digest and runs the probe again. If you move, reinstall at the new location and export a new record.

### Try a reversible change to the record

The record locates an interpreter, a command, and an archive on your machine. Another reader might use the same operating system yet keep the repository on a different drive or under another username. Give them the release and manifest so they can install it and create their own record. Keep your machine's absolute paths in your own copy.

Start Python at the chapter starting directory. Read the original record and save an intentionally incorrect practice copy. Choose another filename if practice-record.json already exists.

Predict the two outcomes separately. Can the installed command still print a version? Can the next chapter accept the altered record?

```python
import json
from pathlib import Path
from install_record import validate
original = Path("install-record.json")
print(validate(str(original)))
changed = json.loads(original.read_text(encoding="utf-8"))
changed["sha256"] = "0" * 64
copy = Path("practice-record.json")
copy.write_text(json.dumps(changed), encoding="utf-8")
validate(str(copy))
```

The last call should reject the copy. Read the final error line, then validate the original again. If that also fails, revisit the recorder's two prompts and check whether the selected wheel and environment still exist at their recorded locations. A healthy command and an inaccurate installation record can coexist. Recover the verifiable record before spending time reinstalling the tool.

Consider the reverse experiment on paper. Leave the record untouched and draw the runtime environment at a new location. Cross out every path the record can no longer resolve.

The interpreter, command, and imported file may all be missing while an archive kept separately survives. Reinstall from that archive and export a fresh record. Give the practice copy a distinctive name so that next chapter you supply only the record that passed validation.

## 13.3 Take a report assignment outside the source tree

Copy the entire demo directory to a fresh location outside the source tree. Open a new terminal in the copy and look for exercise.txt, checks, and work. If the copy tool skipped an empty directory, create an empty work directory yourself. Leave the checks outside work. You will give the assistant permission to change the report while retaining control over the criteria that decide whether it passes.

From this directory, run the absolute command path you recorded, first with --version and then with --help. On macOS and Linux, quote a path containing spaces. In PowerShell put the call operator & before the quoted path. Use the recorded absolute path to the run-env interpreter to run these two lines.

```python
import edualc
print(edualc.__file__)
```

At the terminal you can supply both statements as `-c "import edualc; print(edualc.__file__)"`. Check whether the printed path really lies under site-packages in run-env. If it points into the old source, inspect your current directory and the interpreter you invoked. Two copies can report exactly the same version.

### What to read between approvals

Start the same absolute edualc command with no arguments. At the assistant prompt, enter /model to see where proposals come from, then /permissions to see what actions are allowed. The default exercise follows an offline script. Its configuration constrains the exercise directory, the writable target, and the checks it can propose running. Work only in the fresh copy you just made.

Enter this request at the assistant prompt.

```text
Create work/report.py. Print the first task ID supplied on the command line, or EMPTY if there are no IDs.
```

Enter /diff and locate the proposed target and the line that takes the first argument. Use your two acceptance examples from Section 13.1 to predict which input will make the program exit unsuccessfully. If the proposal touches another location or launches another program, enter /reject.

In the offline exercise, once you have confirmed it creates only the specified file, enter /approve. Writing the file does not run it. Open a second terminal in the copy's work directory, inspect the generated script, then try both inputs with a known interpreter.

```sh
python report.py T8 T3
python report.py
```

The first command meets the first example. If the second encounters an out-of-range index, keep that shortest failing input. Return to the copied exercise root and the assistant prompt.

Enter /verify and inspect the proposed external checks. Read the command and test code before separately approving execution with /approve-tests. Use /evidence to find the failing check by name. The successful first invocation accounts for only one of the two cases.

Enter /permissions update to allow proposals that update the existing target. Give the assistant the failing input and the part of the behavior it should preserve.

```text
The empty argument list fails. Keep first-task behavior and handle zero arguments.
```

Inspect /diff again. The proposal should update the existing file while retaining the successful multiple-ID behavior. After reviewing it, enter /approve, /verify, /approve-tests, and /evidence in order.

Compare the two evidence reports. Which check changed from failing to passing and which passed both times? Enter /exit. To examine rejection, take another copy, reject the update, and repeat the checks against the unchanged file.

### Read the checks as a user would

In the external copy, open the test file under checks. Cover the final comparison and read each input as a user's assignment. The tests run the program in a subprocess, which lets them observe both its exit status and its standard output.

Each check fixes one input. For the empty input, seeing text appear in the terminal proves little. An exception also produces visible text, but on the error stream, and the process exits with a nonzero status.

Make three columns on paper for the supplied IDs, expected standard output, and expected exit status. Fill in one row per external check. Add a third row for a single ID and try it against the approved script in work.

Record what you observe. This gives you evidence about a one-element list. The approved external suite still contains two checks, so keep your manual observation separate when reporting the count.

Imagine an implementation that prints the fixed ID from the first external check whenever the input contains any IDs and prints EMPTY otherwise. It could pass both checks. Choose a different first ID for your extra row and see what the output would have to do. The second end-of-chapter exercise turns that idea into an independent check. When reading a passing report, look at the inputs it exercised before generalizing its result.

Suppose a report from an earlier session already exists in work. Should a fresh create proposal succeed there? Inspect the directory, then replay the initial approval in a fresh copy.

A refusal to overwrite an existing target demonstrates the write boundary. If a new file fails to appear where the target was absent, investigate the proposal and approval instead. Preserve the earlier copy as evidence and begin each new run at a fresh exercise root.

### Try a live session

To observe a real model proposal, take a separate fresh demo copy. In that copy, create .env from .env.example beside exercise.txt. Follow Chapter 2 to set the limit and key. Keep .env out of work and the source tree.

Launch the installed command by absolute path with --live and inspect /model first. Submit the request only when you agree to make that call.

Without a key, stop with the local checks. The model may handle empty input immediately or ask for clarification. Record what it proposes and what you approve. Keep its files as delivered.

In the author's live session with the installed command, the gateway returned `Transport failure`. No proposal or usage receipt arrived, so usage was recorded as unknown. The run stopped at the request. There was no change to review and no live report to accept. The two passing external checks belong to the separate offline copy.

When handing the live record to a colleague, include the action in progress when the error occurred and the last prompt you saw. They can resume at the point of submitting the requirement. Copying an offline report into the live exercise would leave an existing target and change the starting conditions.

Use Figure 13.3 before passing on the exercise. Keep the installation record, original wheel, runtime environment, and external copy's check results. Chapter 14 replaces the report assignment. A reader can supply the record path and work under the acceptance conditions in another directory without bringing your source tree along.

```figure id=13.3 src=cheat-sheet
From another directory, check the launcher, import origin, and report behavior.
```
