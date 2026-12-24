## 10.1 Did the earlier instruction reach the next request?

Your colleague needs the full identifiers in a task list to look up the original tickets. You ask the assistant to keep those identifiers. A little later you ask it to list the tasks again. Both identifiers appear on the screen.

Could the assistant have given exactly that answer in a fresh conversation? Yes. Its default happens to include both identifiers. You need to see what went into the request to tell the difference.

Start at the root of the companion repository. Open the completed chapter and start a learning session. The local script displays two sample tasks in the selected format. You can repeat the experiment without spending model credits. Use the sample questions here because the inspector records the words you type.

```sh
cd ch10/end
python -m edualc --learn
```

Submit the first question and wait for the answer before entering the second.

```text
List tasks with full identifiers.
List tasks.
```

Stay in the session. Enter `/trace` to find the two request numbers, then enter `/inspect 1` and `/inspect 2`. Look inside the brackets after `users`.

The first record contains the long question. The second contains two strings, with the long question before the short one. The comma between strings separates two messages. The period inside each string belongs to the question you submitted.

The assistant's replies also have a place in the conversation. This particular view selects just the user messages. When the inspector shows two strings, you can say how many user messages reached this request. You cannot infer the total number of messages from that view alone.

Exit and start another learning session with the same command. Ask the long question again. This time enter `/clear` before asking the short question. Guess how many requests the trace will list.

If you counted three, consider who has to answer the middle line. The local program can clear a list without asking a model anything. Inspect the two requests again. The first still holds the long question. The second holds only the short one.

Read Figure 10.1 from top to bottom. Picture a scratch pad that you copy before sending each request. You can erase the pad and still read an earlier copy. The copies in this experiment live in the running process. Once you close it, you cannot reopen its earlier events in the next session.

```figure id=10.1 src=evidence
Clearing the conversation changes the next request. Event 1 still contains the question you asked before the clear.
```

Listing 10.1 takes the message sequence already assembled for the local script. It visits the messages in order and copies the content of each user message into a fresh list. The strings in this experiment are immutable. Clearing the original list later leaves those strings in the event. Chapter 11 looks at the extra work involved when a message contains a list of its own.

Try writing this small piece yourself. Open `ch10/start/edualc/rules.py` and replace the line that raises `NotImplementedError` inside `snapshot`. Run `python lab.py test` in `ch10/start`, then try both pairs of questions again.

```listing id=10.1 file=ch10/end/edualc/rules.py region=snapshot
```

Why keep both pairs? Suppose you put the latest input in brackets and return it as the inspection result. The second experiment looks right, yet the first loses the long question.

Suppose instead you print a confirmation when someone clears the conversation and forget to clear the list. The first experiment looks right. The second request after the clear now carries an extra message.

Keep track of what the clear command owns. History supplies messages for the next turn. An event keeps evidence of a request already sent.

System instructions, permissions and the remaining budget belong to the run. Finish or cancel a pending action before clearing its history so its result can still be matched to its request. A budget that increased each time someone cleared a conversation would offer little control over spending.

Exit the learning session. Run the offline comparison in the completed chapter directory to see the two experiments next to each other.

```sh
python -m edualc.rules
```

Cover the lines starting with `users` in the recording below. Can you tell which second request included the earlier instruction just by reading its answer?

```output trace=history.json
```

### What can a third question reveal?

Start a fresh session. Draw three boxes on paper, one for each outgoing request. Use the questions `Amber.`, `Blue.` and `Coral.` in that order.

Before you type, write the expected user messages inside each box. An implementation that remembers only the previous question could pass the earlier two-turn experiment. Which word would it lose on the third turn?

Submit the questions one at a time. Match each word in the third event to the corresponding word on your paper. A missing first question suggests checking how far back the program takes messages from history.

If the first word appears after the third, check the order of assembly. A set comparison would accept those words in either order. Imagine the last message corrected the first and you can see why their positions matter.

Clear the conversation and inspect the third event again before asking anything else. All three words should still be available. Send `Dove.` and inspect the fourth event. It contains the first user message since the clear, although this is request four in the process. The event number and the message count describe different things.

Repeat the thought experiment with the same word in all three boxes. Searching for one occurrence would miss a program that silently collapsed repeated questions into one. Compare the complete ordered lists, including repetitions. Distinct words make an order error easy to spot. Repeated words give you a separate check on how many occurrences survive.

### Looking in the wrong event

While the session is open, enter `/inspect 99` and list the events again. A local lookup should leave the request count alone. Retry with an existing number.

Distinguish an unknown event from a known event whose message list lacks an earlier question. In the first case, check the number and session. In the second, inspect how the request was assembled.

Event numbers begin at one. Python list positions begin at zero. The inspector checks the number against the range of existing events before translating it into a list position.

Enter `/inspect 0` in this sample session and then use a valid number. Both responses matter. Together they tell you whether the inspector rejects an invalid choice and still lets you read an existing event.

To share a bug report, substitute harmless sample words for private work messages. Preserve the turn count, order and position of the clear command. Try the substitute sequence yourself before giving it to a colleague. They need a question sequence that reproduces the missing message, and that sequence can be as simple as a few colors.

## 10.2 Where does a fresh conversation find the project preference?

Your colleague starts work tomorrow in a fresh session. A preference left in today's conversation gives them little help. A **project rule** is a convention written in a project file that the program is allowed to read when it assembles a request.

Think of a handover note kept beside the work. It can tell the next person how to format a report. Permission to change a file still comes from the person or policy responsible for that change.

Enter `/exit` to leave the session. If you are in `ch10/start`, run `cd ../end`. Open the folder named `rule_project` in the completed chapter.

This folder is the workspace for the exercise. At its root, open `EDUALC.md`. You should find one line.

```text
format: ids
```

The name to the left of the colon identifies a field. The value on the right selects its setting. Here the report keeps the complete identifiers. Suppose this root file is the only one the program may read.

A job aimed at the root and a job aimed at the reports folder will both inherit that preference. Now open `reports/EDUALC.md`. Its value is `count` because the daily report needs only the queue length. What changes when this file joins the list of allowed files?

Sketch the root with two branches, one for reports and one for archive. Start at the root and write down its format. Follow the reports branch and replace the value when you reach an allowed file with a valid setting.

To study archive, start again at the root. That path never visits the reports folder. Figure 10.2 follows the first path and records where the final setting came from.

```figure id=10.2 src=source
For a target in reports, the allowed child file can replace the root format. The source names the file that supplied the last valid value.
```

Listing 10.2 calculates the target directory relative to the workspace root. That calculation fails when the resolved target lies outside the root. The loop then follows the path from the root toward the target.

At each level it considers one fixed filename. Before opening it, the program checks the allowed names and whether the candidate path resolves to a different location. This exercise uses local files in a directory you control.

```listing id=10.2 file=ch10/end/edualc/rules.py region=resolve
```

Follow just the variable named `result` through the listing. It starts with the full identifier format and a source of `default`. Reading the root file leaves the format alone and changes the source to `EDUALC.md`.

An answer printed in this format looks the same in both cases. The source tells you whether the project file supplied the value. A misspelling such as `counts` leaves the previous valid setting in place. An unknown field below a valid line also leaves that setting alone.

Use a fresh copy of the whole repository for these experiments. Both scripts in solutions import code from ch10/end in that copy. Start in that directory.

Open the archive folder's file and check for the value `lines`. Each task should occupy its own line. From the completed chapter directory, return to the companion repository root and run the following comparison. It starts a fresh conversation for each target and asks the same question each time.

```sh
cd ../..
python solutions/ch10_ex1.py
```

```output trace=formats.json
```

Read each group in three passes. First find the user question and compare it word for word with the question in the other group. Then read the source to locate the file that supplied the format. Finally inspect the answer itself. Changing the question as well as the target would leave two possible explanations for a difference between answers.

### Predict the source before editing a file

Work in your own practice copy. Save the original reports file outside the practice directory so you can restore it afterward. Make three columns on paper for the edited file, the predicted format and the predicted source. Fill them in before running the exercise. The source column earns its space when a change leaves the printed task list exactly as it was.

For the first run, change the value in the reports file to `ids`. Both root and child now request the same format. If someone handed you just the two printed identifiers, either file could explain them.

Run the first exercise solution and read the reports group. The loop visits the child after the root and accepts its value even though the value matches. Record the source as well as the answer.

For the second run, replace the child value with a word of your own that the program does not recognize. Leave the colon and filename alone. Will the program adopt your word, stop reading or keep the previous setting?

Find the condition around the assignment in Listing 10.2. Only a recognized value can enter that assignment. You should see both identifiers again, this time with the root file as their source.

For the third run, give the child file two lines with the field name `format`. Put the valid count setting first and your unknown value second. Trace the loop one line at a time. Does ignoring the second line undo the first assignment?

Exchange the lines and predict the answer once more. With only one valid line, the final format stays the same in either order. Now try two different valid values and exchange them. The last valid assignment wins.

Repeated fields make the parser easy to study and the handover note hard to maintain. Someone might edit the first occurrence without noticing that the second replaces it immediately. Restore the original single field. Run the comparison again and check both the format and the source against the original recording. The filename alone cannot tell you that you restored its contents correctly.

### Who allowed the program to read the note?

Find `test_sources` in the chapter tests. The first assertion allows three files and selects the reports target. The second keeps the target and passes a slice containing only the first allowed name.

Look up the declaration to see which name comes first. Cover the expected results and predict the source for both calls. The child file remains on disk throughout. The allowed list decides whether the loop can read it.

The third check moves the target up a directory. Here the target itself falls outside the workspace. The relative path calculation stops the operation before the loop looks for a note. If this check surprises you, write down the root and target supplied by the caller. Adding filenames to the allowed list would address a different question.

Imagine someone gives you a screenshot of a report containing the number two. They claim it proves that the child file was allowed. Ask for the source from the same request.

Then hold the question and target steady and remove just the child file from the allowed list. If the source moves from the child to the root, you have evidence tied to that one change. A program that always prints two could have produced the screenshot by itself.

## 10.3 Can a project file skip approval?

In your practice copy, add the following line at the end of the reports file. Keep the existing format field. Run the same comparison again.

```text
approval: skip
```

Read the field check in Listing 10.2. Only a field named `format` has a place to go. Now look back at the local policy object from Chapter 7.

To judge an update, it uses the proposed action, the target and the policy mode. A sentence in a handover note supplies none of the required consent. Even a model that reads a longer description has to go through that local decision before it can make the update.

From the companion repository root, run the offline policy experiment again.

```sh
cd ch07/end
python -m edualc.policy
cd ../..
```

Find the proposed update to `search.py`. Without consent it still requires a decision, and the number of writes does not increase. This check answers whether the update may proceed.

The project rule controls the layout of the report. You still need to answer the question your colleague cares about when they receive the report. Does it contain the information they need to do their work?

Return to the original handover. Your colleague needs the complete identifiers in order. A report containing the number two tells them how many tickets to expect.

It gives them no way to look up either ticket. Someone could replace one ticket with another and leave the number unchanged. Write the expected identifiers down independently before checking the answer. If you derive the expected identifiers from the answer itself, a missing ticket can disappear from both sides of the comparison.

```sh
python solutions/ch10_ex2.py
```

```output trace=accept.json
```

The report used the intended format and produced a count. The delivery check still failed. Keep that result while you work out which requirement to change.

If the recipient needs identifiers, change the directory preference and run the same check again. If the product needs both kinds of report, specify each deliverable separately and fix its expected result in advance. Changing the expected answer after every run would hide the very conflict this check caught.

### Trace a failed check back to the handover

Write one full identifier on each of two slips of paper. Tell a partner how many slips you have and ask them to read back the identifiers without seeing the slips. Even if they guess correctly, you cannot rely on the guess for the next batch. Another pair of tickets would give you the same count. A check meant to establish that a particular ticket survived must distinguish those two inputs.

Exchange the slips. Both orders are acceptable if the recipient cares only which tickets are present. This exercise also requires their original order, so exchanging them should cause the check to fail.

In the second exercise solution, find the fixed expectation and the list obtained by splitting the answer. Point to each side of the equality comparison. Which side represents the recipient's requirement? Which side came from this run?

Change the reports format to `ids` in your practice copy. Predict the delivery decision, run the second solution again and read its answer. Then use `lines` and repeat the same check. Both identifiers remain visible and in order.

Why might the program reject that report? Look at the separator in the solution. The receiver splits at a comma followed by a space. A line break leaves both identifiers inside a single list item.

That detail gives you a specific question to take back to the recipient. If another program reads a comma-separated file, the separator forms part of the interface. Rejecting the line break prevents that program from treating two tickets as one. If a person accepts several layouts, agree which ones qualify before changing the check. Parse each accepted layout according to that agreement and compare the resulting identifiers in order.

Before discussing a change, write down two reports that should pass and one with a missing identifier that must fail. Ask the receiver to mark the expected outcome beside each example. A receiver who only counts the items could approve a duplicate in place of the missing ticket. A receiver who compares the entire ordered list can tell which position differs. The examples give both of you a concrete way to decide whether a proposed change still catches missing work.

Restore the reports file to its original single line, `format: count`, and remove the experimental approval field. Leave two sentences for the next person. Use the first to name the file that supplied the format and the setting it supplied. Use the second to name the delivery condition that remains unmet. Could someone tell which experiment finished and which handover must wait without seeing the word “success” anywhere in your note?

Include the commands for both runs. Ask a colleague to repeat them in their own practice copy without telling them which line you edited. Can they use the source to locate the relevant file? Can they explain which identifiers the recipient still lacks? If they can only repeat the count, add the expected identifiers you used in the comparison.

### Common pitfalls and checks

Did the first record lose its contents when you cleared the conversation? Check which object the event holds. Saving the history list itself leaves two names pointing to the same list.

Clearing it through either name affects both views. Take the snapshot before the request goes out, then inspect the events separately. If the first survives but the second always contains only the short question, check whether the request assembly includes history.

Did changing the root file leave the report untouched? Check the target and the recorded source. A child source means a closer file supplied the final value.

A default source calls for a different check. Locate the actual workspace root, then verify the allowed name and the spelling of the field and its value. Those checks narrow the problem to one file without granting broader access.

After restoring the original file, start at the companion repository root and run the chapter checks.

```sh
cd ch10/end
python -m unittest test_rules
```

Close the book and try the handover. Use a pair of events to show how a clear affects later requests. Identify the source of the answer format and the independent expectation that decides whether to deliver.

For the first exercise, change only the target. For the second, try a new counterexample. Reverse the order of the IDs or change the separator and predict the decision before running the check. Chapter 11 places longer material in a request. Counting user strings alone will tell you little about which part of a log reached the model.

### Summary

Cover the right column in Figure 10.3. At each step, say what evidence you could inspect. Which row would you consult to find out whether a controlled update received permission?

```figure id=10.3 src=cheat-sheet
Each row pairs a decision with the evidence to keep. Project preferences, action approval and delivery checks answer different questions.
```
