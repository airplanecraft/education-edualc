## 4.1 What goes into the next request?

Yesterday the Web team tried to fix the login button. Today you're taking over. You want the team's rule about short labels and the error from the last attempt. Someone also saved the entire output from reading the ticket board.

Would you send all of that to a colleague who asked where to begin? Make two columns on a piece of paper. Put what your colleague needs to read immediately on the left. Put anything worth keeping for a later question on the right.

If you opened the book at this chapter, you can try the handover before writing any Python. Unzip the companion ZIP and open its folder. Find the directory containing ch04.

That's the companion root. Inside ch04 are two separate labs. The start folder has four functions for you to complete, and end holds a working copy. For a quick tour, open a terminal **inside ch04/end**.

Throughout this chapter, `python` stands for your Python 3.12 interpreter. Run `python --version` to check. If your working command is `python3.12` or `py -3.12`, use it wherever a command starts with `python`.

```sh
python lab.py demo 4.1
python lab.py demo 4.2
```

The first command shows what yesterday's team logged. The second shows two ways of choosing what to pass on. Read the line beginning with `Recent only`, then cover it and read the lines below. Which selection could tell you how long the button label should be?

Which could tell you exactly what happened on the *earlier* failed attempt? You can make both judgments offline. Each demo finishes and returns you to your terminal.

To build the functions yourself, open a fresh terminal at the companion root. Start here whether you have just finished the quick tour or worked through Chapter 3. You won't need a previous session. If you're already inside ch04/start, skip the first command.

```sh
cd ch04/start
python lab.py check-start
python lab.py demo 4.1
```

```output trace=window.json
```

Check the path after `Memory lab ready`. Its last folder should be start.

Both copies contain lab.py and memory.py, so those filenames alone won't distinguish them. Leave this terminal in start and open the memory.py beside it in your editor. The demo works before you edit anything.

Imagine the five rows as slips of paper arranged in time order. One states the job, one gives a requirement, one records work already done, and two describe failures. You may take three slips. Which three would tell you what to do, what requirement to respect and where the work last stalled?

Compare your choice with the last three slips. A person who takes the last three knows about both failures. What would they still have to ask the team?

Each slip corresponds to a Python dictionary. Its `kind` names its role. The middle column counts bytes in its `text` field, and the last column previews the beginning of that field.

Read the row marked `done`. It took 440 bytes to store the repeated words, although only the first few fit in the preview. The **context** is the material the model receives with a request.

The log can hold months of observations. Someone writing the program must decide which of them belong in today's context. Follow the completed action from top to bottom in Figure 4.1.

```figure id=4.1 src=window
Find the error that the next request needs. Where can you still find the long record of completed work?
```

The interactive lab can show the full text prepared for the request. Start it at your terminal. When you see `Web>`, enter the two commands in the second block, one at a time.

Leave out the prompt itself. On the first visit the lab opens its long example session. On a later visit, enter `/load W7` before `/context` to load the same five messages.

```sh
python lab.py session
```

```text
/context
/exit
```

Look for the repeated words `read board` in the full request. Compare the ending with the preview printed by the demo.

Only the display changed. If a colleague thinks the program has already shortened the request, show them which command still prints all forty repetitions. The final number after `bytes` counts the assembled lines, including the newlines between them.

This lab measures text in UTF-8 bytes so that you can reproduce a boundary on your own computer. One English letter here uses one byte. The euro sign (€) takes three.

A model service divides text into units called tokens using its own rules. You can use the lab's byte count to test the code below. A bill for model tokens would require a different measurement.

## 4.2 Implement /compact and choose what to keep

Read just the last line of yesterday's session. It says the label was empty. Would a person armed with that fact know whether the team wanted a full descriptive label or a short one?

**Compaction** shortens what goes into the next request while keeping the information needed to continue the job. Here you'll keep a few original lines and use an action number to stand in for a long account of completed work. Fixed rules let you repeat the experiment and see the effect of changing the budget by a single byte.

Before opening the function, measure the smallest request you'd accept. Copy `Fix login display`, `Keep Web labels short` and `W7/A3: empty label` on three lines. Count every space, the slash and the colon. Count a newline after each of the first two lines.

The last line ends with the last letter of *label*. Write down your total. If the budget equals that number, could you put even one space after the final word?

The choice of error depends on the job. Here a colleague wants to resume work from the latest failure.

If they ask about the first failure yesterday, you need its action number and the corresponding log entry. Ordering errors by time can answer “Where did we stop?” A question about a named action gives you a different selection rule. You'll try that change of task at the end of the chapter.

In start/memory.py replace the placeholder definition of `compact` with Listing 4.1. Keep one definition with that name.

The supplied `size` function measures the lines together, using the same newline convention you used on paper. The argument `messages` holds dictionaries in arrival order. The example's error messages already contain text that's suitable for the request.

```listing id=4.1 file=ch04/end/memory.py region=compact
```

Trace the first expression with your finger starting at the bottom of the five rows. The first error you meet going backward is the one to keep. The next expression walks forward, collecting the original task, the constraint and that error in order.

If the required lines alone exceed the limit, the function raises an exception. The session can then ask for a narrower task. Silently cutting the requirement in half would give the next person an apparently complete instruction with a different meaning.

Now follow the loop for completed actions. The proposed line contains the action number in brackets. The function first measures what the request would cost *with* that line.

Only a line that fits joins the result. Save memory.py and run the demo from start. Cover the output and predict whether ninety bytes leaves room for the action number.

```sh
python lab.py demo 4.2
```

```output trace=compact.json
```

Use Figure 4.2 to compare what two colleagues could do with their respective handovers.

```figure id=4.2 src=compact
Which colleague can tell you the team's rule about label length? Point to the line that tells them.
```

The three required lines occupy 17, 21 and 18 bytes. Adding the two newlines gives 58. Start `python lab.py session`, enter `/load W7` at the Web prompt and try `/compact 58`.

Check the word *short* against the original requirement. Reload with `/load W7` and try `/compact 57`. Immediately enter `/context` and look for the long board output.

It is still there. The session only replaces its messages once the function returns a complete selection. Reloading before each trial gives both budgets the same five starting messages.

If 57 also succeeds, check how you measured the lines. Running their letters together gives just 56 bytes.

If 58 fails, look for an extra newline at the end or an implementation that keeps both errors. These mistakes can produce the same complaint about a small window. Counting the actual lines distinguishes them.

Stay at the Web prompt. Enter `/load W7`, `/compact 8` and `/context`. Read the original requirement after the pause.

Now try `/compact 90` and `/context`. Find the reference to W7/A1 in the request. Did the forty repetitions travel with it?

Enter `/exit` to return to the terminal. This limit applies to the lines returned by the compactor. A question you type afterward and a saved preference you retrieve will take additional space in the final request.

## 4.3 Give a fresh session a project preference

Tomorrow you open an empty session. Shortening yesterday's messages helped the person taking over yesterday. Where would tomorrow's session get the Web team's preference for short labels? You'll save one small card outside the conversation.

**Project memory** is a project-specific convention the user agrees to keep and can retrieve later. Each card records the project, a topic, the text of the preference, its source file and the version of that source. A later lookup can check whether the source still supports what the card says.

Compare two statements someone might want tomorrow. “Why did W7/A3 report an empty label?” arose from a single attempt. You can look up that attempt by number. “Use short login labels” is a convention the team wants applied to later work.

Keeping the earlier question among the conventions would make yesterday's failure look like an instruction for every future login change. Asking teammates to retype an agreed convention on every visit gives them another chance to forget it. Before saving a card, ask who agreed to keep the text and when another task would need it.

Replace the `remember` placeholder in memory.py with Listing 4.2. The argument `store` gives the location of the card list. A new card replaces the old one for the same project and topic.

Another project can have a card with exactly the same topic. Watch where the function reads the source file. It reads the bytes once, derives the stored text from them and calculates a version identifier from those same bytes.

```listing id=4.2 file=ch04/end/memory.py region=remember
```

Imagine finding this card a week later. A topic such as *login* alone would tell you little about where to check its wording. Use Figure 4.3 to identify the pieces you'd need.

```figure id=4.3 src=card
Which two details let you locate the original file next week and check whether its contents have changed?
```

Save the file, then start `python lab.py session` from start. At the Web prompt enter `/memory add`. Read the Web.txt location, preference and version.

When asked whether to save, answer `no`. Enter `/memory list`. On a clean copy you should go straight back to the prompt with no card printed. Repeat `/memory add`, read the same proposed card and answer `yes`.

Now enter `/exit`, restart `python lab.py session`, enter `/new` and try `/memory list` again. A new conversation can still list the card. The approved data lives in .practice/cards.json on disk.

If the list was already populated on the first attempt, declining a new save leaves the old entry in place. Use a fresh copy of start for this comparison, or finish the forgetting operation in Section 4.5 before repeating it.

Distinguish the folder that holds your program, the Web.txt file that supplies the preference and the cards.json file that stores the approved list. If a card vanishes after restart, exit and run `python lab.py check-start`. Saving in end and listing in start reads two different stores.

Stay in the empty Web session. For one question, you want to refer to yesterday's error. W7 identifies the Web log and A3 identifies an action within it. Check the original wording, then type a question using only the detail you need.

```text
/trace W7/A3
Why did W7/A3 report empty label?
/context
/trace W7/A3
/memory list
/exit
```

The first lookup displayed an error for you to read. The request preview contains the question you typed. Looking up the same action again leaves the card list with just the display preference.

Open another session and enter `/context` to check whether your temporary question survived the restart. Then try `/trace W7/A9`. If there's no matching action, resist guessing what failed.

Check the two error numbers printed in Section 4.1 and look up A3 again. A colleague given “the third failure” would have to guess which session you meant. W7/A3 gives them both pieces of the address.

A trace in a real project may contain details you have no reason to repeat. Read it, decide which part your colleague needs and may see, and write that part into the question yourself. Someone putting the words “remember this” in a log entry hasn't answered the lab's confirmation prompt. Exit with `/exit` before editing the next function so that Python picks up the saved change at the next start.

## 4.4 Filter by project before searching by keyword

The Web and API teams both have a convention filed under *login*. One team cares about button labels. The other wants codes returned to callers.

Suppose you're writing the next request for the Web team and your search returns both cards. The word you searched for appears in each topic. Which fact would justify including one convention and leaving the other out?

Use Listing 4.3 to complete `find` in memory.py. Start with the current project, then check the topic within that project's cards. Only when those two tests pass does the function read the source file to check its version. A missing file or a version that differs from the saved one takes that card out of the results.

```listing id=4.3 file=ch04/end/memory.py region=find
```

Follow both candidates through Figure 4.4. Consider how soon the function has enough evidence to set the API card aside.

```figure id=4.4 src=scope
Both topics contain login. Which decision excludes the API card from a Web request?
```

Make two rows on paper and give each a project and a topic. Write *Web, login* in the first and *API, login* in the second. Circle the rows that would match if you could see only the second column. Now cover the API row before looking for the topic.

Would changing your query to capital letters change the owner of the remaining card? Find the comparisons in the listing. The project must match the current project. The topic and query are both folded to a common case so that someone typing LOGIN can still find login.

Save the function and run `python lab.py session` again from start. If you're following the read-only tour in end, run the same command there and use the confirmation procedure in Section 4.3 to save a Web card in that copy. The commands in the next experiment belong at a Web or API prompt. Project names in the switch command use the spelling shown.

Enter `/project API`. Check that the prompt now reads `API>`. Enter `/memory add` and read the API.txt preview before answering `yes`. The source should contain the return-code preference.

Enter `/project Web` to switch back. Enter `/context` and record the size of the empty window. Switching projects clears the temporary messages and the previous search. Use this empty request as the starting point for the next comparison.

```text
/memory find login
/context
/exit
```

Read the preference and filename in the request. Could you tell from the question alone that Web.txt supplied the words? The printed source lets another person check the choice.

The API card also matched the topic, and you just saw it saved, yet its return-code instruction is absent. An empty conversation with no search would carry neither convention. Here you made a deliberate choice about what the next request should include.

Run a reverse check. Restart `python lab.py session`, enter `/memory find login` in Web and record `/context`. Switch to API and inspect `/context` *before* searching.

Then enter `/memory find LOGIN` and inspect `/context` again. The empty preview after the switch tells you the Web search didn't follow you. The API preference after the uppercase search tells you the lookup can find a card from the new project.

Each observation answers a different question. An empty result everywhere could simply mean nobody saved either card. Use `/memory list` under each project to establish that there really are two candidates.

Consider a topic for which Web has no matching card at all. Including a similarly named API convention would make an otherwise empty result look helpful, but a Web developer could implement the wrong behavior from it. This function allows an empty selection.

If an applicable rule is missing, the team can supply a source and confirm it. Switch back with `/project Web` and enter `/exit`. Leave both cards on disk for the next experiment.

## 4.5 Correct, recheck and forget a preference

The designer changes the Web preference to “Use full login labels.” You've already saved the old wording. What will happen to a request with a search still active when the underlying file changes? Start `python lab.py session` from start.

At the Web prompt enter `/new`, `/memory find login` and `/context`. Find the line from Web.txt. Leave this session running.

In your editor open the .practice/Web.txt belonging to this copy. Replace all its text with `Use full login labels` and save. At the same Web prompt enter `/context` again, then `/memory list`.

The list still contains the old card. The request has dropped its instruction. Every time the session assembles a request with a search active, it checks the source again. The changed bytes give it a different version identifier.

A list answers “What did someone agree to save?” The request answers “Which saved instructions can I use now?” A missing file would also skip the card. That alone wouldn't establish whether the team deliberately withdrew the rule or someone moved its file. Figure 4.5 shows where to investigate.

```figure id=4.5 src=stale
The old card still appears in the list. Which source must you reopen before approving a replacement?
```

Change one condition. Close Web.txt in the editor and, with the session still running, rename it Web-away.txt in the file manager. Inspect the request and the stored list again. Could those two displays alone distinguish a changed file from a missing file?

Look up the path printed by the list in your file manager. Restore the original filename before restarting the program. At startup the lab creates missing sample files, which would change the evidence in this comparison.

What if you put exactly the original bytes back at the original location? The version depends on those bytes. Copy time and last-opened time play no part. If you try this, pay attention to the end of the file.

Some editors append a newline when saving. Two lines that look identical on screen can produce different versions because of that one byte. When you're unsure, inspect the current source and approve its actual contents. Editing a version identifier by hand would break the link between what you inspected and what the program checks.

Restore `Use full login labels` in Web.txt if you tried the extra experiment. Enter `/memory add`, read the new text and answer `yes`. Enter `/context` to see what the same search now retrieves.

Suppose the team next decides to stop using this as a cross-session preference. Enter `/exit`, then implement `forget` in memory.py using Listing 4.4. Save the file and reopen the session.

```listing id=4.4 file=ch04/end/memory.py region=forget
```

Enter `/memory forget login`, then `/memory list`. Switch with `/project API` and list again. The other team's login card should still be available. Open the Web source in your editor.

Forgetting removes the selected card from the store and leaves the source file under the team's control. For a question such as “Who may deploy today?” or “Is the ticket complete now?”, consult the current permission record or ticket itself. Saving yesterday's answer as a preference wouldn't tell you today's state.

### Recap

To inspect the next request, use `/context`. To recover the wording of a failure, take its session and action numbers to `/trace`. To check what a team agreed to keep, read the project and source in `/memory list`. Follow the source path when you need to confirm which rule is current.

### Try it with the book closed

Switch back to Web and clear the session with `/new`. Which team's card did you just remove? Reconfirm it from the original source. Check that each project has its own valid login card. Include only the W7/A2 failure in a Web question and keep the final request under 90 bytes.

Submit three records. Include the final `/context`, the corresponding `/trace` and the active project's `/memory list`. Mark the selected failure and preference.

Explain how you excluded the other failure and the other project's convention. If you exceed the limit, shorten your question and measure again. Compaction leaves an approved project's wording intact.

Hand just the request to a colleague. Ask them to identify the temporary question and the team's preference and to show how they could check each one. Have them look up the action number to catch a copying error.

Restart the session and see if the temporary question has gone and the preference can be retrieved again. A single successful preview might hide a mistake that saved the error as a permanent preference. Each of your three records lets a reader check a different part of your choice.

Your four functions now live in start/memory.py. Exit the session and run these commands at the start terminal to check them and save your part for the full build.

The next chapter turns a repeated check into a reusable procedure. A preference says what a team wants. A procedure also tells the person doing the work where to look first and when to stop.

```sh
python lab.py test all
python lab.py save-part
```
