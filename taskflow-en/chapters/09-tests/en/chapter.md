## 9.1 Write down the IDs you expect back

“I have two tasks called Login,” a colleague says. “I checked one off yesterday. Will it still show up when I search today?” You could show her the line the assistant changed.

She would still have to work out what happens to her two tasks. Give her a small check she can run instead. By the end of this chapter Edualc will ask permission to run that check and tell her exactly which promises the current files have kept.

Close the assistant from Chapter 8. Unpack a fresh copy of the companion code. The starting directory includes the previous assistant, so you can pick up here without repeating the editing exercise.

Open an editor alongside your terminal. Start at the root of the code package. On Windows you can use the same py -3.12 launcher you used earlier.

```sh
cd ch09/start
cd old
ls
```

In Windows Command Prompt, use dir to list the files. Look for two directories side by side. The application lives in taskflow and the checks you control live in checks.

Start with the supplied files. Copying your entire working directory from yesterday could bring along compiled .pyc files. Later the automated runner will give every run its own empty cache directory.

Read taskflow/tasks.json before opening the search function. T1 has Login in its title and its status is done. T2 also contains Login and is open. T3 contains Export and is open.

Write down what uppercase EXPORT should return. Include the type in your answer. A count of one leaves your colleague wondering which task matched. Even the text T3 alone leaves open whether the caller gets a string or a list.

Find Listing 9.1 in checks/test_search.py. SearchTests groups the checks into a unittest.TestCase class. A function defined inside this class is a method.

Its first argument, self, refers to the instance running the check. Here self.tasks holds the three records read from the JSON file. You will add two methods to this existing class.

```listing id=9.1 file=ch09/end/old/checks/test_search.py region=first
```

The **assertion** in Listing 9.1 uses assertEqual. The expression on the left runs the search. The value on the right comes from your reading of the three records. Compare it with the answer on your paper, including the brackets and quotation marks. If you put a second call to search on the right, both calls can make exactly the same mistake and the comparison will succeed.

```sh
python -B -m unittest discover -s checks
```

This command runs Python’s built-in unittest module. Discovery looks in the directory following -s. The -B option prevents this run from writing bytecode.

Find Ran near the bottom of the output. The starting class contains two methods. One searches for uppercase EXPORT and one searches for paper, which matches nothing. Both can pass while your colleague still sees yesterday’s Login task.

Temporarily rename test_open_export to open_export. Keep its body and indentation, then repeat the command. The count drops even though you left the application and the assertion alone. Discovery first finds files matching test*.py, then looks for methods whose names begin with test.

This book uses the prefix test_. Restore the original name and run again. If both checks disappear, inspect the filename. If only your new check disappears, look at its name and its indentation inside the class.

Before opening the next figure, make two columns on your paper. In the first column copy each title match in the order the JSON file gives it. In the second column copy only the title matches you would offer someone looking for unfinished work. The first place the columns disagree tells you exactly which record to inspect when the assertion fails.

Read Figure 9.1 down the rows. In the old implementation the title comparison admits T1 and T2 to matches. Follow the same records down the final column. The status check should remove T1 before its ID reaches the result.

```figure id=9.1 src=cases
Read down the records for one query. The final row shows the IDs returned to the user.
```

Leave a blank line after the last method in the class. Align the new def with the existing def and indent the assertion four more spaces. For now edit only the file under old/checks.

```python
    def test_hide_done_login(self):
        self.assertEqual(search(self.tasks, "Login"), ["T2"])
```

Run discovery in old. Read the two lists in the failure report in argument order. Find the extra ID in the task data and check its status. If the summary still says “Ran 2 tests” and everything passes, discovery missed your new method. An IndentationError means Python could not even reach the comparison.

Ask your colleague what should happen when two open tasks have the same title. TaskFlow keeps their input order. IDs that already appear in sorted order make a poor example because sorting the results would accidentally give the right answer. Add this method to the same class. Its temporary records exist only for the call, so you can leave tasks.json alone.

```python
    def test_keep_input_order(self):
        tasks = [{"id": "T9", "title": "Report", "status": "open"},
                 {"id": "T6", "title": "Report", "status": "done"},
                 {"id": "T4", "title": "Report", "status": "open"}]
        self.assertEqual(search(tasks, "report"), ["T9", "T4"])
```

Cover the final line and select the IDs yourself. T6 in the middle tests filtering. Placing T9 before T4 tests order. The lowercase query tests case handling.

One failure can have several explanations. If T6 slips in between the two expected IDs, inspect the status check. If the two surviving IDs are reversed, look for sorting. If the result is empty, try the smaller example with just one open record. Run discovery again and switch copies.

```sh
python -B -m unittest discover -s checks
cd ..
cd fixed
```

Open fixed/checks/test_search.py. Add the same two methods to its test class. Compare the queries letter for letter and check both expected lists. The application code is the variable in this comparison. Copying whatever the fixed program prints into its expected list would give you no independent way to judge it.

```sh
python -B -m unittest discover -s checks
cd ..
```

Both copies should discover four tests. The old copy passes the original two and fails both additions. The fixed copy passes all four.

Move from start to end and run the probes. Each creates an empty directory and copies only the registered source, data, and test files into it. The temporary copy is discarded afterward. Stay in end for the remaining probes.

```sh
cd ../end
python -B probe_tests.py old
python -B probe_tests.py fixed
```

These excerpts come from the two recorded runs. Each entry in passed is the full name of a successful case. Read a name from left to right as the module, the class, and the method. Two files can use the same method name and still report distinct checks.

```output trace=old.json
```



```output trace=fixed.json
```

Circle the two names that appear in both success lists. You have performed a regression check. After the repair, you checked the promises that already held as well as the behavior that previously failed. Keep both records so you can compare them with the assistant’s report.

## 9.2 Why approve the test run separately?

Chapter 8 gave the assistant permission to write a specific change after you reviewed its diff. Running a test performs another action. When Python imports a test module, code in that module executes.

A reassuring method name tells you little about what happens during import. Read the supplied checks and the source they import, including the edited section. This exercise runs locally reviewed code. Fixing the command line does not isolate unfamiliar code from your machine.

Your assistant already occupies a Python process while it waits for input. It can start another Python process, a **subprocess**, to execute the tests. The parent chooses the working directory and arguments and can stop waiting when time runs out.

Follow the work in Figure 9.2. The child has to execute the assertions. The parent has to decide independently whether the observations meet the delivery conditions. A model can type a convincing imitation of a test summary without either process doing that work.

```figure id=9.2 src=process
Follow the approval from parent to child, then follow the observations back for review.
```

Open edualc/runner.py under ch09/end. In verify, find the assignment to command. Read each list element as one argument.

The first, sys.executable, selects the interpreter that started the assistant. A second Python installation on your terminal’s PATH cannot silently take its place. Next come -B and the -X option with a pycache_prefix pointing to a fresh cache directory. The remaining arguments identify the fixed check_worker.py script and the report path, run ID, and version assigned for this run.

The model cannot append a command. The parent hands the list directly to subprocess.Popen. Its cwd points to the reviewed exercise root, where checks sits alongside the application directory.

The child gets a small selection of environment variables plus settings for its Python cache. When running discovery by hand, start from the same level. If an import fails, read the path in the error before investigating the search logic. The test may never have reached the function.

Why provide a new cache directory as well as -B? Imagine compiling a correct file and then changing == to !=. The source length stays the same.

Restore the old modification time and a timestamp-based cache can appear current. Preventing new writes still leaves a question about which existing bytecode the interpreter might read. The new cache tree gives this run an empty place to look. From end, try the regression check for this exact situation.

```sh
python -B -m unittest test_runner.VerificationTests.test_same_size_and_timestamp
```

There are two results to interpret. The inner check runs the faulty source and should fail. The outer test verifies that the runner caught the fault and should pass. If the inner failure looks like a broken runner, read the expression passed to assertFalse in test_runner.py. Say aloud what the outer test expects to be false.

Now compare two ways a run can stop. A search that returns an extra ID reaches assertEqual and produces a comparison you can investigate. A test stuck waiting may never reach its assertion. Running out of time tells you the evidence is incomplete. Predict which IDs the following report will be able to list as successful.

```sh
python -B probe_tests.py timeout
```



```output trace=timeout.json
```

The negative exit code in this recording reflects how the recording system ended the child. On another operating system look first for timeout in status. You cannot infer that a particular task ID failed its assertion. The child did not return a complete report. Find the timeout branch in probe_tests.py if you want to vary the wait in your own copy.

Output needs a limit too. Find output.extend in edualc/capture.py. A child can print the same line repeatedly before reaching a failure.

Reading everything into memory and only then truncating the text would already have incurred the full memory cost. The collector takes a small chunk at a time and calculates how many more bytes it can retain. Once the limit is exceeded, it records the interruption. The lines that fit cannot establish what would have happened next.

```sh
python -B -m unittest test_runner.VerificationTests.test_bounds
```

This single outer method exercises two runs. One waits too long and the other prints too much within a short time. Read its two assertEqual calls. For each one, put a finger on the argument that identifies the stopping condition.

Imagine receiving only the dot from the outer test in a message from a colleague. You would know the runner recognized both interruptions, but you would still need the individual report to identify which interruption ended a particular search check.

One dot in the outer summary covers both observations. Explain the next action for each to a colleague. For one you need to locate an unfinished wait. For the other you need to find the source of repeated output.

### Compare two live proposals with the same four checks

The earlier proposal depended on a key called done. In a reviewed temporary copy I kept all four checks and replaced only search.py with the first candidate. Export and the empty result passed. The Login check still found completed T1. The other failure exposed the same mistake among the three Report cards.

I started again with the original search.py and a fresh conversation with the same model. This time I included an example that distinguished the implementations. The example specified both the status and the expected return value. The comparison cannot tell us which individual word influenced the new answer.

You can compare the recorded results below for free. To repeat the experiment, open a fresh copy of ch09/end and review the files. Set up .env there as in Chapter 2. Live calls cost money. Check the outgoing content before you agree to send it.

```sh
python -m edualc --learn --live
```

Here is the second request as entered in the learning terminal.

```text
/suggest Test failure: T1 done and T2 open, expected [T2] but got [T1,T2]. Keep only open matches in input order.
/diff
```

The proposed function inserted these lines before comparing titles.

```python
if task.get("status") != "open":
    continue
```

For a completed record, continue advances to the next iteration. Its ID never reaches append. I reviewed the second candidate and put it into a separate copy of the same test directory. These are the final lines from the two manual runs.

| Candidate input | Final line from the four checks |
|---|---|
| Feature request alone | FAILED (failures=2) |
| Request with example input and expectation | OK |

The second candidate also removed a marker comment. None of the four checks required that comment and the second request did not mention it. If you still need it for Chapter 4’s file-reading exercise, reject the proposal and request a change limited to the condition. Review supplies requirements the checks do not cover.

Your live diff may differ. Inspect the actual field in /diff. Use /reject to decline, or /approve to accept the reviewed change.

Request a run with /verify and authorize it with /approve-tests. Read /evidence before leaving with /exit. Return to the offline exercise below.

## 9.3 Send a failure back to the assistant

Suppose the assistant filters by status and then changes the return value to len(matches). When T2 is the only open match, the answer is indeed one. Your colleague wants to open T2, though, and the number on screen gives her nothing to select. Have the checks judge that candidate before requesting another patch. Run the probe from ch09/end.

```sh
python -B probe_tests.py count
```



```output trace=count.json
```

Why is the no-match case missing too? An empty list and zero are both false in a conditional, but a caller expecting a list cannot use them interchangeably. Give the assistant one small counterexample.

With open task Export, uppercase EXPORT should return ["T3"] and instead returns 1. Ask where the matching IDs should be preserved. Keep the assertions outside the proposed edit.

Try the repair in your own copy. Unpack a fresh end directory and use the registered files from old. Keep fixed for comparison.

If using your handwritten checks, keep the file with four methods. The following Python session creates a new directory called practice, which should not already exist. It copies the named application and test files, then installs the supplied assistant modules in that directory. Every approval now has an identifiable starting point.

```sh
python
```



```python
from pathlib import Path
from shutil import copyfile
root = Path("practice")
root.mkdir()
for name in ("taskflow/main.py", "taskflow/search.py",
             "taskflow/tasks.json", "checks/test_search.py"):
    path = root / name
    path.parent.mkdir(exist_ok=True)
    copyfile(Path("old") / name, path)

(root / "edualc").mkdir()
for module in Path("edualc").glob("*.py"):
    copyfile(module, root / "edualc" / module.name)

exit()
```

Witness the failure yourself first. Keep practice after returning to the chapter root. The evidence experiments will use this very copy.

```sh
cd practice
python -B -m unittest discover -s checks
cd ..
```

Open practice/taskflow/main.py. Follow search.search in demo to the module imported alongside it. In the Chapter 8 review, accept only a condition requiring open status.

Check that matches.append still receives an ID and the function still returns matches. Reject a diff that edits the checks or substitutes a count. Write down your review decision and leave the old file in practice for now. Later you will approve the actual edit and compare the reports in one terminal session.

Can an empty checks directory produce an exit code of zero? Make a prediction before reading the recording. The answer depends on which program translates the test result into an exit code.

```sh
python -B probe_tests.py empty
```



```output trace=empty.json
```

The first line comes from Python’s discover command. The recorded version exits with 5 for zero tests. The second program calls TextTestRunner().run on an empty suite and reaches the end of its script normally.

It never translates the result into a nonzero exit code. The remaining lines show the supplied runner. Require a positive test count explicitly. An empty directory cannot produce a success for a required ID regardless of how a particular command reports the exit.

Consider a single correctly named method marked @unittest.skip. Predict the count after Ran. Will its name appear among the successes?

```sh
python -B probe_tests.py skip
```



```output trace=skip.json
```

The count is one and the exit code is zero. Read passed and missing. The skipped method occupied a scheduled slot without passing its assertion.

Send the missing ID to the maintainer so they know which check to restore. If skipping it was intentional on this platform, agree how to obtain equivalent evidence. The assistant has no authority to remove an ID from the required list.

Find addSuccess on Observations in edualc/check_worker.py. unittest calls it with the successful test object. It preserves the parent class’s behavior and appends test.id() to the list. Failures, import errors, and skips take other paths. Discovering a file, scheduling a method, and successfully executing it are three distinct events.

The child writes its observations to a temporary file before replacing the report at its final name. The parent waits outside the exercise directory and compares the report with its own run ID and file version. A partial file cannot stand in for the finished report. The version includes relative paths and contents. An identical timestamp cannot hide a changed line when the parent recalculates it.

Divide Listing 9.2 into two columns on paper. Under “Which run?” write run_id and version. Under “What happened?” put status, code, count, clean, failed, and passed. The human-selected required set contains the full IDs needed for delivery. The empty set is a subset of every set, so the runner must separately require at least one named check.

```listing id=9.2 file=ch09/end/edualc/runner.py region=gate
```

From ch09/end, enter practice and start the learning terminal. Enter slash commands inside that terminal. The script model gives every reader the same candidate without a model account.

```sh
cd practice
python -B -m edualc --learn
```

Review checks/test_search.py and taskflow/search.py before approving the first run. Look for a count of four and the two failures you saw by hand.

```text
/model script
/verify
/approve-tests
/search
Keep only open matches in input order
/diff
```

At the diff preview, locate the new status condition and follow the code down to the line appending the ID. Use /reject if the change differs from the one you reviewed. Otherwise enter these three lines.

Approve only the edit first and immediately read the evidence. The changed file leaves the previous result on HOLD. Request a new run.

```text
/approve
/evidence
/verify
```

Read the files to be executed again. Approve the tests, then inspect the evidence. Copy required, passed, and missing onto paper.

Name both newly successful cases so your colleague can identify the check covering yesterday’s completed task. Each rerun receives a distinct run ID. Save each evidence display before exiting if you want to share both.

```text
/approve-tests
/evidence
/exit
```

At the system prompt enter cd .. to return to the directory containing practice. Start python in ch09/end.

These calls use the same command handler and specify the practice root and four required names explicitly. The verify request prompts you to review the checks. Without the separate approval there is no observation from this run.

```python
from edualc.runner import handle
from test_runner import REQUIRED
state = {"root": "practice", "required": REQUIRED}
print(handle("/verify", state))
print(handle("/approve-tests", state))
print(handle("/evidence", state))
```

Save the latest report, then approve another run on identical files. Substitute the previous report while leaving the parent’s current run ID in place. Predict the verdict before looking.

```python
previous = state["report"]
print(handle("/verify", state))
print(handle("/approve-tests", state))
current = state["report"]
state["report"] = previous
print(handle("/evidence", state))
```

The verdict should be HOLD. Circle the one condition in Listing 9.2 that distinguishes the runs. Restore the current report and leave its run ID untouched. This time change only the file by adding a blank line.

```python
from pathlib import Path
state["report"] = current
file = Path("practice/taskflow/search.py")
with file.open("a", encoding="utf-8") as stream:
    stream.write("\n")

print(handle("/evidence", state))
exit()
```

The behavior should be identical, but the bytes prepared for delivery differ from the bytes the checks exercised. Approve a fresh run to verify this version. Conversely, identical files cannot supply a success record for another run. This is **test evidence** you can hand to a colleague. It identifies the approved run, the files it exercised, and the successful IDs you can compare with the original requirements.

```callout kind=pitfall
Renaming test_hide_done_login and adding an unrelated test preserves the count. Comparing full required IDs against the success list reveals the missing promise.
```

Start a new check on paper with two IDs sharing a title. Mark one completed, add an unrelated title, and vary the query’s capitalization. Ask a partner which wrong implementation could still pass. If returning the first title match would work by accident, move the completed task to the front.

Keep the old failure, the reviewed diff, the approved version, and the new report. Try a wrong ID with the correct list length and see whether your comparison rejects it. Tomorrow another directory might need counts.

Would four passing checks establish that new requirement? Chapter 10 gives the assistant the directory’s own conventions. First cover the last column of Figure 9.3. Explain your next step for empty discovery, a skip, and a timeout, then repeat in a different order.

```figure id=9.3 src=cheat-sheet
Check the report, version, run ID, and required cases. Identify the next action for each interruption.
```
