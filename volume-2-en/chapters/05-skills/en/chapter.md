## 5.1 Close the wrong T8 on purpose

“The login form is fixed. Could you close T8?” Your colleague works on the Web project. You search for login and find two tickets with the same number. A screenshot showing T8 marked done would look convincing whichever one you closed. What would you want beside that number before you changed anything?

Open a system terminal in ch05/start in your extracted companion folder. Run the following commands one at a time. The first prints your Python version, the directory the workshop uses and the name of the Python file you'll edit later. The second searches the practice tickets. You can run both before writing any code.

```sh
python lab.py check-start
python lab.py probe search
```

Read the line beginning with before login. It contains two names with a colon in each. The part on the left names the project.

The part on the right identifies a ticket within that project. Write the two complete names on separate lines. Beside each one, write the state you expect when you've finished your colleague's request.

```figure id=5.1 src=inputs
Both tickets carry the number T8. Which other part of the request identifies the ticket to close?
```

Cover the project names in Figure 5.1. If someone swapped the two rows, could you still point to the form ticket? Both tickets start out waiting.

Your colleague asked for one change, which gives you an expectation for each row. The Web ticket should end up done. The API ticket should keep the state you saw at the start.

Try a deliberate mistake in the terminal. The probe works on a fresh set of local practice tickets each time you start it. This command chooses the API ticket.

```sh
python lab.py probe search --finish API:T8
```

Compare the line labeled after with the two expectations on your paper. Web still says waiting. API now says done.

Count the completed tickets and the answer is one, exactly the number your colleague asked you to close. Check each name against its expected state and you can point to two errors. The wrong ticket changed, and the intended ticket still needs attention.

Notice where the mistake entered. The search returned both matches and the probe changed the name you supplied. A report saying that search changed a ticket in a different project would send someone to investigate the wrong piece of code. A colleague reproducing this run needs the requested target, the command you typed and both states from the same run.

Repeat the operation with the intended target.

```sh
python lab.py probe search --finish Web:T8
```

First read before. It should show both tickets waiting, including the API ticket you just saw marked done. Each invocation builds its own data in memory. Reading the after line from the previous run as the starting state of this one would make it look as though someone reopened the API ticket. Now check after against your paper, row by row.

Suppose tomorrow's request concerns the login token in the API project. Which marks on your paper would you change before touching the terminal? Keep the names, the search word and the starting states. Change the two expected final states. If someone shows you yesterday's successful output as evidence, you can explain why it fails today's request even though both runs started with the same tickets.

Try handing your notes to another person. Cover the commands and leave the original request visible. Ask which line they would change and what they would inspect afterward.

A person who can point to Web but never mentions API has enough information to make the change. They still need a reason to check its effect on the other project. Save that observation for the instructions you write next.

If your terminal shows three greater-than signs, you started Python by itself. Enter `exit()` there to get back to the system terminal before running the commands above. If Python reports that it cannot open lab.py, open ch05/start in your file manager and open a terminal there. Run the directory check again. Opening a file in an editor leaves a separate terminal in its previous directory.

## 5.2 Write instructions someone else can follow

Imagine leaving an instruction card with the practice tickets for the next shift. Someone looking through a drawer can read the short description at the top to decide whether to take the card. Once they choose it, they need the details underneath. What would you put on the card so a colleague who missed your demonstration could repeat the check tomorrow?

Open skills/isolation/SKILL.md inside ch05/start. Keep a backup outside the skills folder. Open a blank draft beside it and work from your notes first.

Start the first line with the exact text `Purpose: `, including the space after the colon. Finish the line by describing when someone should use these instructions. The folder supplies the name isolation. The purpose tells a reader what problem the instructions solve.

On the next line write `Input:` and name the information you need. Try giving someone the request “Close the login ticket.” They can search using the word login, but they still need to know which project and which ticket number. Spell out all three inputs. If a search returns only a match in the other project, a familiar ticket number alone gives them no reason to continue.

Write down what the reader should record before changing anything. Can they reconstruct the two starting states from that record? Ask them to request approval before making the change.

Then give them a way to check the result. Specify which names to look up again, what should have changed and what should have stayed the same. Include a sentence beginning with Stop that says when to halt and ask about the discrepancy.

A **skill** is a named set of instructions you can bring into a task when you need them. The card earns its place when different people repeat the check and one of its steps is easy to miss. A colleague who just wants the current state of one fully identified ticket can read that state directly. There is little reason to maintain a procedure for that single observation.

Compare your draft with the supplied file, sentence by sentence. Point from each input to the corresponding piece of your notes. For each stop condition, identify an observation that would trigger it. Save your draft as the project copy of SKILL.md. From the system terminal in ch05/start run the section check.

```sh
python lab.py test 5.2
```

The check looks for the strings `Input:`, `approval` and `Stop`. A passing result tells you those strings survived the edit. An instruction to skip approval still contains the word approval. To find out whether your instructions communicate the intended procedure, ask someone to follow them. You can also play both roles and write down the decision at each step.

Begin with the wrong-target case from the previous section. Have your partner play the person responsible for the project. Say which practice ticket you intend to close and show both starting states.

If the partner approves a change to Web, run the probe with that target and compare both rows. If the partner asks you to wait, leave the change pending. Your record should end at the last observation you made.

Now try the request “Finish T8 for login” without supplying a project. A reader can search and report two matches. Before changing anything, can they point to a sentence that tells them exactly what to ask? If they stop only because they remember yesterday's mistake, move the missing-input check ahead of the instruction to change the ticket. Give the revised card to someone who has only the new request.

Make one more change to the conversation. Your partner identifies Web but says to wait until testing finishes. On your paper, mark the target as confirmed and leave approval pending.

The two decisions can happen at different times. When approval arrives, compare the current states with the ones you recorded before proceeding. A change in the meantime might require another conversation about what to do.

Reading a card gives a program text. Someone still has to perform the actions it describes. Here you explicitly run the probe in your terminal.

The little assistant you'll start next can read the instructions into its session. It has no command to close a ticket. If you later connect a tool that can change tickets, that tool needs its own approval check.

Restore the supplied project copy before continuing. Check the layout once more. Cover everything below the first line and decide when to use this file.

Then cover the first line and try to follow the procedure. If all the steps share the purpose line, someone selecting the skill will find nothing underneath. Keeping the two parts separate also gives you two distinct places to look when a skill appears in a list but its instructions seem to be missing.

## 5.3 List available skills and load one on request

At the start of a shift you might scan the cards' descriptions, then set the drawer aside until you need a particular procedure. **Skill discovery** means finding the available files and recording enough information to list and locate them. The resulting directory of entries is an index. Each entry needs a path so the program can open the file again after someone chooses it.

A printed directory stays as it was when you made it. The files it describes can change while your assistant is running. You can use that difference to check which information the assistant kept at startup and which information it went back to disk to read.

```figure id=5.2 src=index
Follow the project file from startup to use. At which step does the assistant read the instructions below the purpose line?
```

Start with the first two boxes of Figure 5.2. Open skills.py in ch05/start. You'll replace the unfinished body of discover.

The caller supplies a dictionary with two entries. The project entry points to the skills folder. The user entry points to user-skills, a directory inside this practice folder that represents one user's collection. You can complete the example entirely in your extracted copy.

```listing id=5.1 file=ch05/end/skills.py region=discover
```

Enter the function in Listing 5.1. Begin with an empty dictionary. Under each root, look for files named SKILL.md exactly one directory down. A missing root supplies no matches.

For each match, open the file as UTF-8 text and read its first line. Strip the surrounding whitespace. A valid header begins with the specified purpose marker and has some description after it. Skip a draft with an empty description.

Look at one entry before moving on. The first nine characters of the header hold the prefix, including its trailing space. Store the remaining description together with the path.

Use the source and the parent folder name to make the dictionary key. On paper, write project:isolation on the left. On the right, leave room for the two pieces you would need to display this entry and then find its file.

Save skills.py and run the assistant from the terminal.

```sh
python lab.py
```

At the skills> prompt, enter the following two commands on separate lines.

```text
/skills list
/context
```

Find project:isolation and its purpose in the list. The next response should be (empty). Here context means the skill instructions already added to this session. Discovery gave the assistant enough information to offer a choice while leaving that collection empty. Enter /exit to return to the terminal before editing the functions it will use on its next startup.

Complete the full-name case of select in skills.py. When the requested name contains a colon, look up the entire name in the index. Return the name if it exists and raise a ValueError for an unknown name. You can copy that branch from Listing 5.3 in the next section. Leave the handling of names without a source until then.

```listing id=5.2 file=ch05/end/skills.py region=load
```

Implement load using Listing 5.2. First ask select for a unique name. Follow that entry to its stored path and open the file.

The first call to readline advances past the purpose. Read the remaining text and return it with the selected name. This is **lazy loading**, waiting until the instructions are requested to read their body. Listing the available names alone gives you no reason to read the steps.

Run the check from the system terminal. It discovers a temporary copy of the project file, appends a new step and then asks for that skill.

```sh
python lab.py test 5.3
```

If you stored the whole file during discovery and returned that old text, the new step will be missing. Check which function opens the file when the request arrives. After the test passes, start the assistant again with the same terminal command as before. Enter the two commands below and find the instruction about stopping when either project is missing.

```text
/skills run project:isolation
/context
```

The run command reports the name it loaded. The context command shows what your session received from the file. The ticket states are still a separate observation. To report a change to a ticket you would need to run a tool capable of making it and check the result. Loading a paragraph about searching tells you which search to perform.

Keep the assistant open. In your editor, add a temporary remark at the end of the project file and save it. Enter /context before you run the skill again.

The assistant shows the copy it already holds. Run the full name again, then inspect the context. There are now two copies of the procedure and the remark appears only in the second. Remove your remark from the file when you finish.

Try one failure while you can still see the path. Exit and start a fresh session. List the skills, then rename the project file to SKILL.hold in your file manager. List again.

The purpose survives in memory, but running the full name now reports a file error. Inspect the context to see whether the failed read added anything. Rename the file back to SKILL.md and retry inside the same session. The stored path works again.

If you move the entire skill into a differently named directory, restart the assistant so discovery can record its new name and path. Restarting also picks up edits to the purpose line. It clears the list of instructions loaded in the previous session. You can distinguish these effects by asking two separate questions when you reopen the assistant. Which purposes can you list, and which bodies can you already see in context?

## 5.4 Choose between two skills with the same name

Suppose the team has revised the isolation check, but your own copy still has the same folder name. A short request to run isolation could now bring either procedure into the session. Even if a machine always lists the team copy first, a colleague reading the short request has no way to tell which version you meant. Give the two copies a difference you can recognize in the loaded text.

Inside ch05/start create a user-skills folder if needed. Inside that, create isolation and copy the project file into it as SKILL.md. Keep the purpose line intact. Remove only the final sentence from the user copy, the one that tells you to stop if the other project changes or either project is missing. Open the two files side by side and check the folder paths before saving.

Exit any running assistant with /exit. Start it again from the terminal with `python lab.py` and enter /skills list. Before running either skill, match each displayed name to the file in your editor. The two entries can have identical purposes. The source at the beginning of the name is the clue that distinguishes the files in this list.

```figure id=5.3 src=source
Both folders are named isolation. Which source contains the instruction to check for a missing project?
```

Figure 5.3 describes the two copies you just made. In another collection the user copy could be newer. To determine what a particular file asks a reader to do, read its body. Exit the assistant and finish select in skills.py. For a request without a source, compare the short name with the part after the colon in each index key.

```listing id=5.3 file=ch05/end/skills.py region=select
```

Trace Listing 5.3 using the entries on your screen. Zero matches means the name is unknown. With one match the program returns that complete key.

With two matches it reports the available choices and waits for you to make another request. This decision happens before load opens a file. The assistant should therefore have no new instructions to show after an ambiguous request.

Start a fresh assistant and try the short name first. Enter these lines at its prompt.

```text
/skills run isolation
/context
/skills run user:isolation
/context
/skills run project:isolation
/context
```

The first request asks you to choose a source, and the first context is empty. After the user request, examine the end of the instructions. After the project request, look for the extra sentence in the second body.

If you hand this check to another person, give them the full name and identify the sentence you relied on. The name locates the current file. Someone can still edit that file tomorrow.

Exit, temporarily rename the user copy to SKILL.old and start the assistant again. Predict what the short name will select. If both sources still appear, check whether you are looking at a session that started before the rename.

If neither appears, return to the terminal and run `python lab.py check-start`. Compare the printed folder with your editor's path. A file directly under skills is one directory too high for the discovery pattern.

Restore the user's filename. In that file alone, replace the ordinary colon in the purpose line with a full-width colon (：). Save, restart and predict the result of running the short name.

The directory and filename both match, but the first line no longer begins with the required prefix. That entry never reaches the index. The remaining project entry makes the short name usable. Inspect the list to see which copy disappeared.

Restore the exact prefix, including the ordinary space after the colon. Restart and try the two full names again. To check ambiguity after those successes, write down the current context, try the short name and compare what you see afterward. The earlier bodies should still be there. A fresh session makes the same test easier to read because you start with an empty context.

Consider a proposed change that silently selects the first matching entry. On paper, list the project copy first and apply that rule. Reverse the order and apply it again to the same request.

Which reader would now miss the instruction about an absent project? In Listing 5.3 a change in order can affect how the choices appear in the message. It takes an explicit choice to bring either body into the session.

Here is the recorded offline demonstration. From ch05/start, `python lab.py demo all` runs the fixed examples using the completed companion implementation. The command requests are supplied by the demonstration. The recording shows what each request did. To test your own implementations, use the test command below.

```output trace=isolation.json
```

### Save your work and try a different check

In the system terminal in ch05/start, run these commands in order. Save your module after all the checks pass.

```sh
python lab.py test all
python lab.py save-part
```

Close the book and write a card for sorting today's tickets. Sort smaller priority numbers first. Within a priority, place the smaller ticket number first.

Use T9 and T2 with priority 1 and T1 with priority 2. Exchange the starting positions of the equal-priority tickets and follow your instructions again. If the two results differ, identify the missing decision in the card. Check your order from `ch05/start`.

```sh
python ../../solutions/ch05_ex1.py
```

For the second exercise, keep two inspection cards with the same short name. Only the project copy should tell the reader to stop for an empty project. Select the version that contains that instruction and quote the sentence that supports your choice.

Compare the two sources from the same directory.

```sh
python ../../solutions/ch05_ex2.py
```

Today someone remembered to request the skill. How could you arrange for a check to happen every time someone calls the tool?
