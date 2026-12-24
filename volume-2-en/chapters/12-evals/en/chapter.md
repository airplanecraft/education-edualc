## 12.1 Both branches passed. Which commit do you accept?

You ask TaskFlow for the API board. API appears at the top of the page. The first ticket underneath belongs to Web.

The person who wrote the terminal view sends you a passing test. So does the person who wrote the board. Before you ask either person to change their work, find out what happens when a user opens the application containing both changes.

Open a Bash terminal at the root of the extracted companion, where you can see the ch12 folder. The exercise needs Python and Git. You can start here with the supplied files even if you skipped the previous chapter. Run these commands in order.

```bash
cd ch12/start
python lab.py check-start
python lab.py init-repo --completed
```

The first Python command prints the version it used. The second creates a local practice repository and prints paths labeled cli, board and main. Each path leads to a working directory with its own files. The command also remembers this group of directories for later checks. If you initialize again, it creates another group and remembers that one instead.

Leave this terminal in start. You'll edit your evaluator there. Open a second Bash terminal and type `cd` followed by a space and the printed main path in quotes.

Copy only the path. The text after the main path is a commit identifier. Use this second terminal for the application and the Git commands below.

The CLI branch contains a completed terminal view. The board branch contains a completed board view. Each change belongs to a commit, a saved version you can identify later. Figure 12.1 follows both commits into main. First read the latest commit on each branch, then check for local edits.

```bash
git -C ../cli log -1 --oneline
git -C ../board log -1 --oneline
git -C ../cli status --porcelain
git -C ../board status --porcelain
git merge --no-edit cli
git merge --no-edit board
git log --graph --oneline --all
git merge-base --is-ancestor cli HEAD
echo $?
git merge-base --is-ancestor board HEAD
echo $?
```

```figure id=12.1 src=merge
Follow the two view commits. Which directory can run the application with both changes?
```

Read these lines a few at a time. The two status commands should print nothing. If either prints a filename, pause before merging.

Check the working directory and determine who edited that file. A merge brings over committed work. A teammate can have a perfectly good fix open in an editor that has never reached the branch.

The graph shows the history you now have in main. If Git opens a page of output, press q to return to the prompt. HEAD names the current commit.

Each ancestry check asks whether that branch's latest commit is reachable from HEAD. Run each echo immediately after its check. Bash keeps the exit status of only the last command. You want zero both times.

If you kept your own branches from Chapter 11, check their tickets as well as their history. Open tasks.json in main. The dispatch exercise needs three API tickets, T8, T9 and T10.

An older practice repository might contain just one. Use the newly printed main directory if your data differs. One API ticket cannot reveal a mistake in the order of two ready tickets.

## 12.2 Why does an API heading sit above Web tickets?

Stay in the second terminal. Before opening the source, collect an example that another person can reproduce. Use the same spelling of API for both application commands. The last command prints the path to a newly generated HTML file. Open that file in your browser.

```bash
python check.py cli
python check.py board
python main.py ready API
python main.py board API
```

Copy three things from the page onto paper. Write down the heading, the tickets under Ready and the complete lines under Waiting. On a separate line copy what the terminal printed.

Keep the file open. The next time you generate the board, TaskFlow writes a different file. Refreshing this tab will keep showing your original evidence.

The terminal gives T8 followed by T9. Both tickets belong to API and can start now. T10 is open too, but it needs T9 to finish first.

On an API board the waiting column should therefore say T10 waits for T9. Compare that prediction with the page. T5 belongs to Web, and the accompanying waiting line describes Web's T8. Where could the project change for an entire column at once?

Open main.py in the printed main directory. Find the function called show and follow its project argument. The ready command passes it to cli_view.view.

In the board command the heading also takes its text from project. Look separately at the call that supplies left and right. What would those two variables contain if the user requested Docs? Figure 12.2 lets you follow the heading and the rows independently.

```figure id=12.2 src=route
Trace the selected project through the heading and through the rows. Where does Web enter the board?
```

In the call to board_view.view, replace the quoted string "Web" with the variable project. Leave the rest of the function alone. Save the file.

Run the board command again for API and open the new path. Read the whole waiting line. Then run the same command with Web in place of API. Web should still have T5 ready and T8 waiting for T5.

A tempting fix is to make the board view itself always return API tickets. Imagine giving that change to the Web team. Their heading would still look right, and now their first ticket would belong to API. Choosing the project is the caller's job. The same view must be able to receive either value.

Inspect and commit your one change in main. A commit gives the next person a precise version to test.

```bash
git diff -- main.py
git add main.py
git commit -m "Route selected board project"
```

The earlier green tests still tell you something. Open check.py and look at the call to the view. The test passes each project directly to that function.

It never asks main.py to choose the argument. Keep that test for mistakes inside the view. To catch this particular failure next time, start the application as a user would, then compare what came out with what the tickets require.

## 12.3 How do you catch two views making the same mistake?

Imagine two open tickets with equal priority, T9 followed by T2. Both views print T2 first. Would you ship?

Chapter 5 used a local rule that favored the smaller ticket number. Here the contract preserves input order. One old preference applied in both views can make them agree on the wrong answer.

An **independent oracle** is an expected answer you derive separately from the code you're checking. For TaskFlow you can construct one from tasks.json and the rules on the tickets. Suppose the code accidentally drops the second ready ticket. Calling the same code to make the answer sheet would drop the ticket there too.

Give each project its own line on paper. Ignore completed tickets. Put open tickets with unfinished prerequisites under Waiting, with the identifier each one needs. Order the ready tickets by priority.

Keep project names attached while you work. Web T8 and API T8 are different tickets. For Docs write down two empty lists. An empty project is a particularly clear way to expose a board that always displays Web.

Return to your first terminal in ch12/start. Open evaluate.py and implement check_outputs. The first two arguments hold your expected ready tickets and waiting lines.

The next three contain the actual terminal rows, the board's ready rows and its waiting rows. Return the names of the comparisons that failed, in that order. A correct result should produce an empty list.

Listing 12.1 shows one implementation. Follow the expected ready sequence through its two uses. Both the CLI and the board get marked against the same answer sheet. Converting each sequence to a list lets you compare items in order even when one caller supplies a tuple.

```listing id=12.1 file=ch12/end/evaluate.py region=check
```

Run `python lab.py assess` in start. For each project, the driver starts the terminal command, then asks the board command for a page and reads that file. It collects the list items inside each HTML section. The terminal prints EMPTY for an empty result, so the driver converts that single line to an empty sequence. The HTML already has empty lists.

Make one deliberate mistake in your practice copy of main.py. Change the board argument back to "Web", save, and run assess again from start. API and Docs should each fail board-ready and board-waiting.

Web should pass. Restore the argument to project, save and rerun until all three pass. This check reads the sections in document order. A change to their position on screen also deserves a look in the browser.

### Give the evaluator a wrong answer

Draw five columns. Keep the expected sequences on the left. Put the actual CLI, board ready and board waiting sequences on the right.

Start with a correct copy of the API example. Which column names should appear in the result? Keep this control case. An evaluator that objects to every submission would easily pass a test containing only faulty submissions.

For the second case, erase T9 from both ready outputs. Leave the answer sheet alone. Ask a colleague whether the two displays agree.

Now uncover the answer sheet and ask whether the ticket list is complete. For a third case, restore the correct values and reverse the tickets in the board's ready column. For a fourth, start again and print the terminal's last ticket twice.

For the fifth case change just the waiting line to T10 waits for T8. The count of cards, the ready sequence and even the waiting ticket's identifier all look right. A colleague following this line could finish T8 and still find T10 blocked. Which comparison should point them to the source of the wrong advice?

Predict the failed names for all five cases before looking at Listing 12.2. The slice ending in minus one reads the sequence in reverse. Adding a one-item list makes a sequence with one extra ticket. If you converted everything to sets, which two changes would become invisible?

```listing id=12.2 file=ch12/crosscheck.py region=cases
```

Run the cross-check one directory above start. It imports the function you just edited. If an assertion fails, read the last printed label and compare those three actual sequences with your two fixed answers.

```sh
cd ..
python crosscheck.py
cd start
python lab.py assess
```

The five small cases check the evaluator without opening any page. The last command checks the whole trip. If the small cases pass and the application fails, open the new page and compare its section text with the reported failure. Wrong tickets on the page send you back to the project argument. Correct tickets missing from the extracted rows suggest a problem reading the HTML.

Suppose the team adds a rule for ties. Tickets at the same priority should appear in arrival order. T8 and T9 currently have different priorities.

Design a new pair with equal priority, let T9 arrive first, then swap their arrival order. Write down the two expected sequences before looking at a view. Save that pair for the person who accepts your final project.

## 12.4 How long did the two branch checks take?

In the first terminal, still in start, run the local comparison. Before reading the seconds, check that each row includes both results.

```bash
python lab.py compare
```

The program goes to the two branch directories associated with this start folder. Each child process runs its branch's content test. For the serial measurement, the program waits for the CLI test to exit before starting the board test. For the parallel measurement it can start both children before either finishes. It stops the clock only after both have returned.

Your clock measures elapsed time, including the time it takes to start the Python interpreters. The branches already contain their finished edits. Nobody is writing code, approving a proposal or waiting for a model during this command. Record the numbers with enough context that somebody reading them tomorrow can identify what finished. Figure 12.3 shows where each timing ends.

```figure id=12.3 src=cost
Follow both branch checks to their exits. Where would you add the time to merge and test the user entry point?
```

The following recording comes from the completed chapter demo. The path labels identify its practice directories. Read the two timing lines together.

Next, read the results by project. Both branch checks passed before the merged application returned wrong board rows. The second set of project results follows the one-argument routing fix.

```output trace=merge.json
```

Repeat the comparison three times in the same start folder. Write each pair of times on a single line and leave room for the two test names. If one measurement skips the board test, would you use it to promise an earlier finish? Inspect what each run completed before explaining any difference in speed.

There are other differences you cannot isolate from this sequence. The serial run always goes first. The second run may find files already available in memory.

Other programs may be competing for time on your computer. A shorter parallel run tells you how long those two checks took together on that occasion. It leaves open how long the next pair will take.

Now give the two developers a different ticket. Both must change the value returned by the same function in main.py. What can they start before agreeing on its shape? Write one acceptance example for the shared result and agree on who changes that interface. The view work can proceed separately once each caller knows what it will receive.

If you want to measure time to delivery, start the two approaches with the same unfinished files and end them at the same acceptance check. Include assignment, review, any rejected draft, both commits, their merge and the final user command. Today's local timings cover just one part of that trip. Write the name of that part beside your numbers before moving on to the model records.

## 12.5 Which model draft would you approve?

Return the first terminal to the companion root with `cd ../..`. Here compare.py reads two saved experiments. Each used a real local Qwen model to complete the terminal and board files.

The model received the starter source, the required interface and sample tickets. You can review its answers offline. The clock in the saved experiment measured requests to the model. Running the reader now measures none of those requests again.

The model examples use the integration tickets for the next chapter. Web still has T5 ready and T8 waiting for it. API has T8 and T9 ready.

Docs is registered and empty. Before you open either draft, choose a project that can expose a board returning two empty lists. Would a check on Docs alone give you enough information to approve it?

```sh
python compare.py first
python compare.py replay
```

The first command reads first-attempt.json. Look for the return line under both schedules. Each board draft sets its title but returns two empty lists.

The replay command first shows that rejected board, then reads the revised responses from view-runs.json. Find each view function in the output. For the board, follow the requested project into both function calls.

Between rounds the author changed only the board prompt. The revised request explicitly asked for a call to ready followed by a call to waiting, each with the current project. It ruled out empty placeholder lists.

The model still had to supply the source. In this exercise the reader checks a proposed module against the expected Python syntax tree. An equivalent expression with a different structure could require manual review.

The recordings contain eight requests to qwen3:4b, running under Ollama with Q4_K_M quantization. Each table row covers a CLI request and a board request. Within a round, both schedules used identical prompts for each role. The clock started before dispatch and stopped after both responses were saved. Token counts sum both requests in the row.

| Round and schedule | Input tokens | Output tokens | Elapsed seconds | Request overlap, seconds |
|---|---:|---:|---:|---:|
| First, serial | 351 | 69 | 24.332 | 0 |
| First, parallel | 351 | 69 | 3.477 | 2.054 |
| Revised, serial | 362 | 71 | 4.439 | 0 |
| Revised, parallel | 362 | 71 | 5.376 | 1.684 |

In the first serial request, load_duration was 18,784,703,208 nanoseconds. Loading the model alone took about 18.785 seconds. By the time the parallel requests began, the model was already in memory. Both schedules also delivered the same faulty board. A promise based on the difference between the first two rows would ignore the cold start and the cost of another draft.

In the revised round the two schedules produced identical files. Each used 433 tokens. The parallel requests overlapped for 1.684 seconds at the client, yet the pair finished 0.937 seconds later.

Two threads can wait simultaneously while the service queues work. For a check on the overlap, subtract the later start from the earlier finish in the usage records. Treat a negative result as zero.

Each schedule consumed 853 tokens across both rounds. If the allowance had been 800, repeating both requests after the rejection would have exceeded it. Local API charges were zero for both schedules.

Electricity and equipment costs were unmeasured. Keep review, merge and testing time separate when you quote this table. You have one ordered comparison per round.

### Who chose the tool?

At the companion root run `python model_lab.py history`. The player pairs a saved assistant tool request with the saved result by their call identifier. Read the function name and the line that came back.

The model chose read_line and retrieved source for search. That old interaction supplies evidence of tool selection on another task. The two-file experiment above assigned the target files in advance.

Return to ch12/start. In evaluate.py implement record_decision using Listing 12.3. Accept history, local or live as the source, a nonblank string as the request identifier and a real Boolean for approval.

Raise ValueError for invalid input. In particular, Python treats the nonempty string "no" as true in a condition. Converting it with bool would reverse the reader's intended decision.

```listing id=12.3 file=ch12/end/evaluate.py region=decision
```

The function returns a dictionary. Its caller can save it alongside the request. An approval for an earlier draft belongs with that draft's identifier.

To see a complete independent run on your machine, run `python lab.py demo` from ch12/end. It merges two prepared local commits, demonstrates the misrouted board, repairs the argument and tests again. Run the same command in start to exercise your own evaluator.

## 12.6 What happens if the planner asks to read the rules?

Return to the companion root from ch12/start with `cd ../..`. Look at a different question about dispatch. The planner gets a choice between proposing a division of work and asking to read project rules. If it chooses the second tool, what evidence would justify telling the two developers their assignments are ready?

Run the local request preview. It displays the synthetic tickets, the tools offered for each request, the model and the reserved budget. It then checks local configuration. A nonzero exit caused by missing configuration is expected on an offline machine. You can continue directly to the test below.

```sh
python model_lab.py check
```

The preview describes a plan request and two draft requests for deepseek-flash. Its reservation is USD 0.0105 per request, or USD 0.0315 for three. A reservation limits what a process may send.

It cannot tell you how many tokens an actual response consumed. Restarting the process also starts its budget counter again. A report on spending across several runs needs records from each run.

Open model_lab.py and read live as a piece of Python. You can trace both possible paths without invoking the function against a provider. The function first saves the planner's message in plan.json.

Find the condition that checks the selected tool. If the planner requested read_rules, this program stops there. The saved request tells you what the model wanted to read. You would need a tool result to say what rules it received.

If the tool is delegate, inspect the proposed strategy and reason. The program prepares the CLI draft first and the board draft second. The word parallel in a plan does not start two threads here. Each draft request has its own possible stopping points. Check the proposed tool name, the target filename and the type of the proposed source before accepting the text.

Rehearse both paths at the companion root. The test supplies its own replies instead of contacting a provider. It creates temporary directories for the records and removes them when finished.

```sh
python tests/test_model_lab.py
```

Follow the case that returns delegate, propose and propose in turn. It leaves candidate text in the temporary run folder. The test opens board.txt to check what it contains.

It also checks whether board_view.py appeared in the working directory. Why inspect both paths? A program could save a correct review copy and still replace the active file before the reviewer had made a decision.

Now follow the case that returns read_rules on the first call. The count of simulated sends increases by one. The test expects the stop and checks its message.

There is no second request for a CLI draft in this run. The test verifies how the program responds to that choice. To estimate how often models make the choice you would need a different collection of observations, including the number of actual planner requests.

For an externally obtained run record, separate elapsed time including confirmation from time spent waiting for the service. Label a missing cost as awaiting verification. The two local checks, the replay of Qwen requests and this simulated planner test each have different start points and different evidence. On your own handoff, attach the file or command that supports each claim.

### Follow one change all the way to the board

The stopwatch in Section 12.5 stopped at the drafts. What would you tell the colleague who still has an unusable board? Stay at the companion root. Open DISPATCH.md and run the following command. You need Git and the expanded companion linked at the start of the book.

```sh
python dispatch.py replay
```

Open dispatch-runs/auto. The planner asked to read the tickets, then chose serial work. Compare the source in auto-board0.json and auto-board1.json. The drafts are identical, yet the decisions differ.

The exercise deliberately declines the first one. Find the new request ID in result.json before following the approved copy into its branch.

Now look at auto-route.json. The model changed double quotes to single quotes around Web. Predict the result for Docs. Would approving this tiny diff fix anything?

The reviewer built into the exercise rejects the call and supplies the exact expression on the retry. Open auto-retry.json, then read the before and after rows in result.json. The replay checks both public commands after merging and again after the repair. This run measures a guided correction. To test independent debugging, what clue would you remove?

The forced serial run took 21.622 seconds through the clean repair commit. Parallel took 21.342. Each made seven requests and used 1,157 input and 189 output tokens. Even the planner's own serial run finished faster at 20.080 seconds. Check the cache counts in DISPATCH.md before you credit scheduling for a fraction of a second.

### Close the book and hand off the evaluator

Return to your original ch12/start. Run the tests on your two functions, then save your part for Chapter 13.

```sh
cd ch12/start
python lab.py test all
python lab.py save-part
```

Give a colleague a result with the right ready tickets in the wrong order. Ask them to build the expected sequence from the tickets and identify the failed column. Then give them an approval stored as a string. Hand over your evaluator, one observed failure, the passing result after correction and the source of each piece of evidence. For this offline exercise, record zero new model calls.
