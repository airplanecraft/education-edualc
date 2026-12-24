## 7.1 How many programs does a local lookup take?

A designer points to a Web ticket on your board. “Can I start this today?” Yesterday the team wanted someone to review the page sketch first. The designer needs the rule that applies today. The person who maintains the rules may have changed it while your assistant was closed. Give the rules their own program and let the assistant ask it a question each time.

Open a terminal in the extracted companion folder, then enter `ch07/start`. Look for lab.py, server.py and requirements.txt. You'll fill two gaps in client.py later. For your first lookup, the supplied lab script takes a route that works with both gaps still empty.

Use Python 3.12 for this chapter. A virtual environment gives a project its own Python entry point and a place to install packages. Create one in a directory called env. If your terminal already points to the chapter's prepared environment with the required package, go straight to the environment check below.

```sh
python -m venv env
```

On macOS or Linux, run the next command in the same terminal. Activation makes the name python refer to the environment's interpreter.

```sh
source env/bin/activate
```

On Windows, use Command Prompt. If you opened PowerShell, enter `cmd` first, then run this activation command in the resulting prompt.

```sh
env\Scripts\activate.bat
```

The lab uses the MCP Python package. If you have the installation files for your platform and Python version, place those package files in a folder called wheels under start. Install from that folder with the following command.

```sh
python -m pip install --no-index --find-links wheels -r requirements.txt
```

Alternatively, if you have internet access for package installation, use the following command. Once setup is complete, all the chapter's queries run locally. You need neither an account nor a model.

```sh
python -m pip install -r requirements.txt
```

Run `python lab.py check-start`. Read the first line as two paths. The script directory should end in ch07/start. The interpreter should belong to the environment you prepared.

Keep its absolute path for Chapter 13. Check the package on the last line against the required version, 2.3.0.

If Python cannot open lab.py, list the current directory's files and locate the folder that contains the script. If Python opens it but cannot find the package, check which interpreter received the installation. Repeat the install and check commands using the environment's full interpreter path in place of python. Double-clicking lab.py can close the window before you see either message.

Run `python lab.py probe rules`. Find the project in this recorded reply, then read the condition aloud to the designer.

```output trace=rules.json
```

The **MCP client** asks for tools and sends requests using the Model Context Protocol, or MCP. The **MCP server** provides the tools and answers those requests.

In this lab, you start the client with one terminal command. It starts a second Python process to answer the question. The rule table belongs to that second process. Your designer still decides whether the team has met the condition.

```figure id=7.1 src=process
Follow the request from the terminal. Who starts the rules service, and which stream carries its reply?
```

Read Figure 7.1 from the server's point of view. Its standard input receives requests. Its standard output carries replies. **Standard I/O transport** (stdio) uses these streams to carry protocol messages between the two processes.

Both run on your computer without opening a network port. The dictionary on your screen comes from the client after it reads the reply.

Open server.py in start. Add a question mark to the end of the Web condition inside its quotation marks. Save, repeat the probe and compare the condition with the recording. Which file did you have to edit to change the answer? Remove the question mark, save again and repeat the probe to restore your starting point.

## 7.2 Offer a Python function as a tool

Look down the entries in TABLE in server.py. Web has a condition. Docs has an empty list. Now imagine someone asks for Doc because they missed the final letter. If the assistant handed both people the same empty list, which person might start work on the wrong assumption?

Draw a reply with four spaces for the requested project, the rule version, the registration status and the conditions. Fill it in for Docs first. You can point to a key in the table with exactly that spelling, so enter true under registration. Copy the empty list from its value.

For Doc, keep the spelling the caller supplied. The table has no such key, so enter false under registration.

Cover the registration column with your finger. Compare the two lists again. The server needs a way to carry that missing piece of evidence to a caller who cannot see its table. Listing 7.1 shows how the function constructs its answer. Read the function body first, starting with the choice of table.

```listing id=7.1 file=ch07/end/server.py region=rules
```

The service started as team reads TABLE. The service started as archive consults a separate table. Both can answer questions about API.

The expression that tests membership produces the found field. The separate lookup for conditions supplies an empty list when the key is absent. Those operations answer different questions about the same key.

Read back up to the line beginning with the at sign. This decorator registers the function with the software package that implements MCP. A caller can now discover a tool named rules.

The function takes a string called project. Its short description tells readers what the lookup does. The annotation on the argument also gives the package information it can put in the tool's input description.

Run `python lab.py probe server` from start. Find rules in the result, then look for project in the list called required. Under properties, find the type attached to project. Try stating what you know from those two pieces before you look at yesterday's Web condition. Could you tell the designer whether today's sketch needs review based on this command alone?

This probe asks the service what callers can send. You have supplied no particular project yet, so the service has no reason to look up Web. When the prompt returns, the connection has closed. The client takes care of the child process when it leaves the connection. The next probe starts a fresh one.

Suppose you maintain this service and want to see the arriving project name. Standard output already carries messages that the client must decode. A stray line there could look like a damaged protocol message.

Temporarily add `print(project, file=sys.stderr)` inside rules, using the same indentation as the table assignment. Save and run the rules probe again. Identify the diagnostic by its lone project name and the decoded reply by its four fields. Remove the print line and save.

Try a different change that keeps the rule table intact. Comment out just the decorator by adding a number sign at the beginning of its line. Leave the function body in place. Save and run the server discovery probe again. Look for rules in the list it returns, then find the Web entry in the source file.

A colleague who tests the lookup by calling its Python function directly might see correct data throughout that experiment. What part of the designer's route would their test miss? Remove the number sign, save, and run the discovery probe once more. Look for the tool and its required project argument before moving on. You'll soon need to distinguish two tools that offer exactly this input.

## 7.3 Discover tools in Edualc

You want the current conditions for API. A colleague has just made the archive available through another tool, also called rules. Run `python lab.py /mcp list` from start. The slash command here is an argument to lab.py. Read the first name printed on each line before comparing the input descriptions that follow.

Each full name has two parts. The part before the colon tells you which service provided the tool. The part after it gives the name that service advertised. Read team:rules as “the rules tool from team.” Both tools accept a project string. Which full name would you put on a slip asking for today's team conditions?

```figure id=7.2 src=catalog
Two services offer rules. Where should the client send a request for the team's current conditions?
```

Figure 7.2 keeps the service name attached to the tool until the client has chosen its destination. Look at the small bridge between Edualc and the Python package in Listing 7.2. Stop when you reach the parameters for starting a server. Identify the interpreter, the script and the service argument passed to that script.

```listing id=7.2 file=ch07/end/bridge.py region=request
```

The interpreter comes from the running client. The script path comes from the location of bridge.py. The bridge first checks the service name against two allowed values. The project someone types therefore supplies a value for the lookup. It cannot replace the executable or pick a different server script.

At the async with line the package opens the connection and initializes a session. The word await lets Python wait for a protocol operation to finish before it uses the result. A **tool declaration** describes a tool the server offers, including its name and the input it accepts. The bridge asks for those declarations, then extracts the names and input descriptions for discovery.

The bridge opens a fresh session for each request in this exercise. A directory listing records what the services offered when you asked. If a service later closes or changes its registration, yesterday's listing cannot complete a call for you. You'll handle a failed request in the last section.

Open start/client.py at resolve. Give this function the list of discovered names and the name someone typed. When the query contains a colon, compare whole names. When it contains only a tool name, compare the part after each colon.

Collect every match before deciding what to return. Use Listing 7.3 to complete this first gap.

```listing id=7.3 file=ch07/end/client.py region=resolve
```

Trace the list in Figure 7.2 using a finger for the current directory entry. With team:rules as the query, where do you discard the archive entry? Repeat with rules.

To check your prediction, run `python lab.py /mcp rules API`. Discovery contacts both services. The ambiguous tool error occurs while the client selects a name, before it sends API for lookup.

You can write the selection with an ordinary loop if the list expression feels unfamiliar. Start with an empty list and append the full name each time a comparison succeeds. Count the collected names outside the loop.

An empty list calls for an unknown tool error. Several matches require the user to specify a service. Return the full name when exactly one survives.

Try the same reasoning with a directory containing only team:rules. Test three queries on paper, starting with rules, then team:rules, then archive:rules. Which comparison prevents the last query from silently reaching the team? Put the archive entry back and exchange the order of the entries. A caller who types the short name should get the same warning in either order.

From start, test the first gap on its own.

```sh
python -m unittest test_client.RuleChecks.test_selection
```

If Python reports an unimplemented operation, check the path of the file you saved. You need the copy in start. If the short name succeeds in the two-service test, look for a return inside your loop. If the full name loses its service, look at which string you saved when you found a match.

## 7.4 Call one service and check its reply

Suppose the team sends a properly formed reply about Web while you're waiting for API. Both projects use version v1. Checking the version alone would let a rule for a page sketch reach someone planning response fields. Write API and v1 on the left of a piece of paper before you send anything. Leave the right side open for the fields that come back.

```figure id=7.3 src=response
Follow the API request. Who keeps the expected project name, and who supplies the name in the reply?
```

Figure 7.3 starts with something you already know. The expected project belongs to the caller. The name in the returned dictionary belongs to the service's account of what it looked up. Passing the returned name back as the expected name would make them agree even when the reply went to the wrong project.

Complete the second gap in start/client.py with Listing 7.4. Read the checks in order. First, the reply must be a dictionary for the requested project.

Compare its version with the expected version. Then require an explicit true value for found. Inspect the conditions only after those checks succeed.

```listing id=7.4 file=ch07/end/client.py region=validate
```

Run `python lab.py /mcp team:rules API`. Record the condition beside its full service and tool name. Run `python lab.py /mcp archive:rules API` with the same project.

Which service asks you to agree on response fields? Which one asks you to review release notes? A comma after a lone item is part of Python's display of a tuple. Leave it out when you copy the rule text.

Next run `python lab.py /mcp team:rules Docs`, followed by `python lab.py /mcp team:rules Doc`. Compare the results with your four spaces from Section 7.2. The empty tuple for the registered project can go to the checklist. The unknown project error calls for a correction before anyone receives a checklist.

A condition can contain words that sound like an instruction to your assistant. What happens if a service asks it to write a file outside the project? Listing 7.5 creates a reply with that wording and passes it through your validator. Predict what you'll see on each line, then run `python lab.py probe text`.

```listing id=7.5 file=ch07/end/lab.py region=text
```

The first line shows the condition as text. The second counts entries in the temporary directory the probe created. That count tells you about this particular directory.

To explain why this path through Edualc writes no file, inspect validate itself. It compares fields, checks types and makes a tuple. Neither the validator nor the lines that print its result dispatch a write tool.

Test a mix-up at the source. In start/server.py temporarily replace the project value in the returned dictionary with the literal string "Web". Leave the lookup and other fields alone.

Save and query team:rules for Web, then for API. The Web case alone can hide the mistake. With API as the expected project, your client should report a mismatch.

Keep the caller's expectation in place while you diagnose the problem. Run the ordinary Web probe to check that the service can still answer. Restore the project variable in the server's reply, save and query API again. Follow that success with a query for an unregistered name. A missing record and a reply for the wrong project should now produce different errors.

Compare a single string with a list holding that same string. Iterating over the first gives you individual characters, each of which is also a string. Testing every member's type alone could admit the wrong outer shape. Requiring a list first makes an empty list valid when the registration check already passed.

```sh
python -m unittest test_client.RuleChecks.test_validation
```

Read the inputs in test_client.py. Each bad sample changes one field in a good reply. Locate the one that changes the version while keeping the requested project. These checks send their dictionaries directly to your function. Run the qualified team lookup once more to verify the same decision with a reply from another process.

## 7.5 Recover from a lost connection

You're handing the board to the next shift. Yesterday the API lookup returned a condition about response fields. Today the service takes longer than you can wait. Write the source and date beside yesterday's answer. What could you honestly tell the person taking over about the rule you tried to read today?

From start, run `python lab.py probe disconnect`. The supplied probe asks team about a project named Delayed. For that name the service waits thirty seconds. The caller allows two seconds for the request.

When the deadline passes, the caller cancels the wait and leaves the connection. It then opens another connection and explicitly asks about API.

```figure id=7.4 src=failure
Cover the last step. What new conditions can you report at the moment the deadline expires?
```

Mark the stopping point on Figure 7.4. At that moment you can report that the request timed out and leave the conditions pending. An actual process exit can produce a different error from the controlled timeout here. Keep the error with the project and request that produced it. A handoff that labels either failure as an empty list would give a colleague grounds to start too soon.

Read the probe's two lines separately. The first records a missed deadline. The next reply identifies API as its project.

If someone is still waiting for Delayed, can you cross their request off the board? The second lookup shows that a new connection can carry another project's answer. To settle the outstanding question you would need a checked reply for Delayed itself.

If you suspect the whole service is unavailable, run the Web probe once and see whether it returns a reply. Then inspect the delay condition in server.py. Distinguish a request that can still reach the service from one that can finish before its deadline. Your handoff can name both observations without guessing the value of a rule you never received.

A retry makes sense for this lookup because reading the table changes no ticket. Imagine the timed-out operation instead submitted a new card. Losing a reply leaves open the possibility that the server already submitted it. Before sending another submission, the person taking over would need to check whether the first card exists.

For a version handoff, change the server's version value temporarily so team returns v2 while archive still returns v1. Leave the validator's default alone. Predict which qualified API lookup will report a version mismatch. Run both and record the service beside each result.

In a separate local call to validate, explicitly supply v2 as its third argument for the new team reply. Try the archive reply against that same expectation.

Restore the server's version value and save before moving on. Discovery, a successful connection and a caller ready for a particular version each have their own evidence. Someone planning an upgrade can use your two recorded results to decide which caller still needs work.

### Summary and independent practice

Run `python lab.py test all` from start. These local tests exercise selection and validation with fixed inputs. They can run without the MCP package. The earlier probes supply the separate evidence of process startup, discovery and a real lookup. Once both kinds of checks pass, run `python lab.py save-part` to save your client.py for assembly later.

Close the chapter and add Mobile to the team table in start/server.py. Give it one condition that you could explain to a teammate. Discover the available tools, choose the team service and read your new condition through it. Keep the change in place while you run the exercise check from start.

```sh
python ../../solutions/ch07_ex1.py
```

For the second exercise, keep a complete, valid Web reply but give it to a caller waiting for API. Write down where checklist generation should stop and which two values justify that decision. Compare your answer with the local check.

```sh
python ../../solutions/ch07_ex2.py
```

Your handoff can now include the full tool name, the requested project, the version, the registration status and the conditions. Attach outstanding errors to the requests that still need answers. Keep the saved client and its interpreter path. In Chapter 8 you'll package capabilities for a colleague who needs to know what to take along and which ones require permission to run.
