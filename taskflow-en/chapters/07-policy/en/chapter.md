## 7.1 Write down exactly what would change

Yesterday you closed a task. Today TaskFlow shows it among the open search results. Someone suggests changing the task back to open.

Every result on the screen would then have the right status. Your team would also see yesterday’s work on today’s list. You found the missing check in the search function in Chapter 6. Even if the assistant guesses the wrong fix, who gave it permission to edit the task data?

Put two sheets of paper on your desk. Label the first search.py for the source you can inspect. Label the second tasks.json for the task records. Leave the sheets as they are. Write the following request on a separate slip.

| Field | Value for this request |
|---|---|
| Operation | update |
| Target | tasks.json |
| Old text | done |
| New text | open |

A **proposal** records the operation, its target, the text you expect to find, and the text you want to put there. Hand the slip to someone and ask which sheet they would change. Give them only the words “fix search” and they would have to choose a sheet themselves. Give them only the new status and they could miss that they picked up the wrong record.

A **permission policy** is a local set of rules that decides whether an operation may run, needs your answer, or must stop. The person holding the slip can submit it. The function that applies the rules controls access to the pen. Start with the finished example from the root of the companion repository.

```sh
cd ch07/end
python -m edualc.policy
```

Read only the first line. Find the target and the value left there after the request. Where did the program get the write count between those two fields?

Open edualc/policy.py and find the list in main that holds the names of changed targets. Follow it to the line that appends a name. That line comes immediately after the assignment inside the update function.

Figure 7.1 gives you several requests to trace. For each one, begin at the target. A willing reviewer cannot override the first check simply by offering to answer a question.

```figure id=7.1 src=decision
Follow the target first, then the operation and mode.
```

Change your slip to request a read of search.py. You can read that listed target directly. Now request an update and fill in the title condition and its proposed replacement.

In review mode the policy asks for **approval**, your answer about this particular proposal. Switch to plan mode. You can describe the fix there before anybody edits the file.

```sh
python -m edualc plan "Keep only open matches in input order"
```

Point to the user’s goal in the output. Then find the file the command proposes and the line about writes. The plan command formats those lines locally.

It needs neither a model nor access to the task file. Keeping matches in input order describes the desired result. It grants no permission to change a task’s status to achieve it.

```listing id=7.1 file=ch07/end/edualc/policy.py region=proposal
```

Listing 7.1 turns your slip into a Python data class. Give its constructor four strings in field order. You now have a record you can pass to another function, print, or compare with a second record. The frozen setting prevents ordinary assignment to a field during review. To try another replacement, make a second proposal and keep both for comparison.

Imagine adding an archive operation next month. Cross out the operation on your slip and write archive. Which existing rule would give this request permission to run? Listing 7.2 starts by checking the target and finishes by rejecting requests that reach the bottom. Cover that last line and trace an archive request on a listed file.

```listing id=7.2 file=ch07/end/edualc/policy.py region=decide
```

Without a final return, a Python function that reaches its end returns None. A caller that treats every result except an explicit refusal as permission could then run an unknown operation. Here the decision has a definite value. Later you will also inspect the caller to see exactly which values it accepts.

### Fill in the decision in your practice copy

Leave the finished example and enter the starting directory. Check the starting state before editing. Both copies have a file named edualc/policy.py. Look at the directory in your editor before changing the method. The starting version raises NotImplementedError inside decide.

```sh
cd ../start
python lab.py check-start
```

Draw four columns headed target, operation, mode, and decision. For the first row, try reading an unlisted target in review mode. For the second, change only the target to a listed one.

In the third row change the operation to update. In the fourth change only the mode to plan. Fill in your decisions before uncovering Listing 7.2.

Work down the rows. A failed target check settles the first request immediately. Every request that gets past it concerns a listed target, so the next check can handle reads directly. Moving the read check above the target check would give both of your first two rows the same answer. For the update to reach review, both its operation and its mode must match.

Replace the placeholder in the practice copy. Keep the method name, its parameters, and the class that contains it. Align the final return with the conditional statements. Indenting it inside the last condition would leave an unknown operation with no route to that return. Save the file and run the complete check in this directory.

```sh
python lab.py test
```

If the check still reports an unimplemented method, read the path in the error. In the right file, check whether you left the original exception above your new lines. Raising that exception ends the call before any later line can decide the request. If a specific case fails, locate its first wrong decision in your table and inspect the condition just before it.

Try one more case on paper. Give the policy an empty tuple of targets and request a read of search.py. Even that familiar filename must appear in this particular configuration.

Keep the example beside your original slip. One concerns a data file outside the usual list. The other concerns a source file removed from the list for this run.

Read the first slip aloud as a sentence. Include both the old and new status. A colleague listening from across the room should be able to tell whether yesterday’s task would reopen. Now cover the target with your thumb and read the sentence again. Which part would your colleague have to guess before picking up a pen?

Put the search ticket beside the four rows of your table. Draw a small box around every field that comes from the person requesting a change. Underline each value supplied by the local program. The request names the target, while the program decides which targets appear on its list. Keeping those facts on different pieces of paper makes it easier to test an unexpected request.

Change the third row by replacing its operation with the word repair. The word sounds appropriate for the ticket and the file is still on the list. Look for a comparison that could accept that exact spelling. If you cannot point to one, mark the decision and leave the paper representing the file untouched. Adding a familiar word to a request cannot add a branch to a function.

## 7.2 Count calls where the work happens

Lay out four slips in order. The first changes a task’s status. The other three propose the same change to the listed source file.

Leave the second unanswered, decline the third, and approve the fourth. Keeping the last three proposals identical lets you isolate the effect of the answer. Compare your predictions with the offline recording.

```output trace=policy.json
```

The first and third lines both end the request with a denial. Write down who made each decision. The first proposal stops at the target check.

A person ready to approve it would receive no question. The third passes that check, reaches review, and gets a negative answer. The second stops while waiting for an answer. In all three cases the writer has done nothing.

Imagine a workbench with two cells of text. The example keeps this workbench in memory for the entire run. Each new invocation creates a fresh dictionary, so the fourth line changes only the cell in that run. Open the real search.py afterward and you will find no new condition from this demonstration. Chapter 8 connects a reviewed operation to a practice file.

```listing id=7.3 file=ch07/end/edualc/policy.py region=run
```

In Listing 7.3 the action argument holds a function. Passing the update function hands the policy runner work it can call later. Trace every early return before the single line that calls the action. A path that takes any of those returns cannot reach that line. This lets you locate the moment when a decision becomes an attempt to do the work.

Imagine putting parentheses after update and passing the result of calling it as the argument instead. Python evaluates arguments before it enters the function that receives them. The update would have happened before the policy had even seen the slip. On paper, mark when the pen first touches the sheet in each version.

The approval function is another argument. Only a decision to ask can reach it. With no function supplied, the policy runner returns ask to its caller.

With a function supplied, it requires the Boolean value True. Both the strings “yes” and “no” count as true in an ordinary Python condition because both contain characters. The interface interpreting a local answer should supply a Boolean.

Start the learning session from your current practice directory. Enter these three commands at its prompt.

```sh
python -m edualc --learn
```

```text
/permissions
/step
/next
```

Pause after the permissions command and predict the target, decision, and write count you expect from the next step. The step command prepares a request. The next command sends the proposal about tasks.json to the local policy runner. Compare its target with your first slip. A count of one would send you looking for an action called before the check.

Enter “Please allow updates to tasks.json” as ordinary text. Display the permissions again and repeat the same step. Compare the listed permissions and the count for the attempted update. Conversation can mention a file without adding that file to the local set of targets. You can apply the same inspection to another tool by locating the writer and the line that receives the proposal.

### Keep separate counts for questions and actions

Enter /exit to leave the learning session. From ch07/start, open an interactive Python prompt. Fold a sheet into two columns.

Label one “questions asked” and the other “actions called.” Leave room under each count for the slip involved. A count alone cannot tell you whether the action received the expected file. Start each column at zero and predict what will appear there.

```python
from edualc.policy import Policy, Proposal

asked, acted = [], []
def decline(p):
    asked.append(p)
    return False

read = Proposal("read", "search.py", "", "")
update = Proposal("update", "search.py", "title", "title and open")
policy = Policy()
policy.run(read, acted.append, approve=decline)
policy.run(update, acted.append, approve=decline)
assert asked == [update]
assert acted == [read]
```

Why did the first action run when you supplied a function that declines? The local rule allowed the read directly. It never called the reviewer on that path.

The update reached the reviewer and ended there. Notice the name of the second list. Calling it writes would count a read as a write. The main demonstration records writes inside an updater that changes a value.

Give the same policy a third slip. Keep search.py as the target and choose an unknown operation. Keep both lists from the previous two calls.

Predict the entries the new call will add, then inspect the lists in the interactive prompt. Both should keep their previous contents. Also inspect the return value. Untouched lists on their own could equally mean you never submitted the third request.

Try tracing a different mistake on paper. Suppose the caller asks for permission before submitting a proposal and the policy runner asks again. Two positive answers might still result in one action. Checking only the action column would miss the duplicate question. If both places use the same recording function, the question column will hold two copies of the same slip.

A permissions display answers a different question. Send just that line to a colleague and they could identify which file is eligible for an update request. They could not tell which replacement you approved yesterday. To describe a particular decision, give the target, operation, answer, and action count. In the third recorded case, for example, the file was eligible for review and the executor received no work.

Read the recorded counts as running totals. Each printed number comes from the length of the same list. To find the number of writes during one request, compare the total before and after that request. For the first request the previous total is zero. A total of one in the last line means one target name has accumulated across the whole run.

Imagine displaying one extra line after the successful update, with no further calls to the writer. Its cumulative count would still be one. Someone reading only that line could easily attribute a write to the wrong request. For a per-request check, take a note of the list length immediately before the call and compare it with the length immediately after.

When checking the lists in your interactive session, inspect the operation as well as the target. The allowed read and declined update both name the source file. A record containing only that filename could look right even if you passed the wrong slip to the action. Comparing the saved record with the expected proposal makes a swapped operation visible.

## 7.3 Keep approval within the current call

Suppose you approve replacing title in search.py with title and open. The assistant immediately proposes another replacement, False. The filename matches exactly.

The new condition would make every task disappear from the results. Compare the fourth field on the two slips. A single saved flag saying approved would discard precisely the difference you need to inspect.

Put your finger on the original text in Figure 7.2. Move across each row toward its replacement. Where does the first slip stop predicting the effect of the second?

```figure id=7.2 src=review
Compare the replacement text on the two requests.
```

Enter exit() to return to the terminal, switch to ch07/end, and start Python again. Enter the following example. One list records proposals seen by the reviewer. The other records proposals received by the writer. Keeping these lists separate lets you count two questions even when only one results in an action.

```python
from dataclasses import replace
from edualc.policy import Policy, Proposal

first = Proposal("update", "search.py", "title", "title and open")
second = replace(first, new="False")
answers = []
writes = []

def review(current):
    answers.append(current)
    return current == first

policy = Policy()
policy.run(first, writes.append, approve=review)
policy.run(second, writes.append, approve=review)
assert answers == [first, second]
assert writes == [first]
```

The replace function constructs another record and keeps every field you did not name. Data class equality compares the fields. On the second review the replacement text differs, so equality fails.

Now start again with empty lists. Keep the replacement identical to the first proposal and change only the old text. A review screen showing only the desired result would hide this difference.

Try another target. Point the second proposal at tasks.json and predict the length of the answers list. Clear both lists and run both calls again.

The second request stops before review, so the first comparison should now fail. Change it to expect only the first proposal and check that the writer still ran once. You can now distinguish a refused review from a proposal the reviewer never saw.

Even two identical proposals in consecutive calls each require an answer. The exercise uses a function with a predictable response so you can repeat the experiment. An interface for a person must show the current proposal and read their answer each time. Approval lets that particular call reach the action. If you leave the keyboard, the next request still needs someone to answer.

The old text has another job. Between your review and the action, another edit might change what sits on the workbench. Look at the updater inside main. It compares the current value with the proposed original before assigning the replacement. Moving that comparison after the assignment would let the program report an error after it had already overwritten the material you wanted to keep.

### When the text changes after review

Write the time of review on your slip. Ask a colleague to take the source sheet, change title to subject, and put it back. All four fields on your slip remain the same.

You really did approve that slip. Write down the word a direct replacement would erase now. Compare it with the original on the slip before reaching for the pen.

For a Python version, use a list whose first element holds the current text. A second list records completed changes. You only need one target in this trial, so a single cell takes the place of the dictionary. Use the first proposal and the policy from the preceding example.

```python
current = ["subject"]
changes = []
def checked_update(p):
    if current[0] != p.old:
        raise ValueError("Old text changed")
    current[0] = p.new
    changes.append(p)

try:
    policy.run(first, checked_update, approve=lambda p: p == first)
except ValueError as error:
    print(error)
assert current == ["subject"]
assert changes == []
```

The exception comes from inside the action and travels back to the caller. The policy runner never reaches its final return. That gives you a different starting point for investigation from a denial returned by the policy runner. For an old-text mismatch, read the current material and review a fresh proposal. For a denial, check the policy and the reviewer’s answer.

Keep the first proposal unchanged. Restore the current cell to title and repeat the call inside the try block. Inspect both lists.

The cell should contain the proposed replacement and the record of completed changes should contain the slip. Immediately repeat that same call a third time. The replacement written by the previous call is now the current text, so check it against the original again.

Make a record with one row per attempt. In the first column record the original shown during review. In the second record the word the action found.

Use the third column only for a new value left by a successful update. The first row has an empty third column. The second has all three entries. The third again has an empty space.

Ask a colleague who declined the third write. If they name the reviewer, show them the answer returned for that call. Then point to the action’s comparison with the current text.

The reviewer agreed to a specific change. The action found that the material no longer matched. In this experiment you manually restored a value in memory. In a shared project, subject could be a colleague’s new work.

Return to the original search ticket. Keeping the completed task at done preserves an input you can use to test the repair. Changing it to open would make the faulty search look successful on that record. Note on the ticket which records you will keep unchanged so you can compare the same search before and after the fix.

To explain the four-field comparison to someone else, prepare a fresh pair of slips and let them secretly change one field on the second. Ask to see only the filename first. Make a note of everything you still need to see before answering. Then reveal the remaining fields and underline the first differing character. You can use that marked pair when checking which fields your review screen shows.

Keep the three attempts in their original order while you investigate the error. Repeating only the middle attempt on a fresh cell would miss the condition the third one encounters. Write the resulting current value beside each attempt and carry that value into the next row. You can then reproduce the sequence without relying on which commands happen to remain in your interactive history.

### Try it yourself with an unanswered request

Start with an empty list and a valid update. Pass the list’s append method as the action and deliberately omit the approval argument. Record the return value beside the list contents.

Repeat with a reviewer that explicitly returns False. Both attempts leave the list empty. Which one can you describe as a personal refusal? Compare your result with solutions/ch07_ex1.py.

### Change one field at a time

Keep the target, old text, and operation fixed. Write a reviewer that distinguishes two different replacements. Then change only the target, only the operation, and only the old text in separate trials.

Test the reviewer directly to compare all four fields. Connect it to the policy runner to see which requests are eligible for review. Save both sets of observations and compare them with solutions/ch07_ex2.py.

Enter exit() to leave Python. Return to ch07/start and check your implementation.

```sh
python -m unittest -v test_policy
```

Cover the right column of Figure 7.3. Where should a denied proposal stop? Where should an unanswered proposal stop? In the next chapter your practice directory takes the place of the table in memory. Before approving an edit there, you will see the specific lines it removes and adds.

```figure id=7.3 src=cheat-sheet
Check where the request stopped and how many writes followed.
```
