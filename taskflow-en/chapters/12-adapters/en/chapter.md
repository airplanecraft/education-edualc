## 12.1 Does changing the request format mean reading the file twice?

You can already ask Edualc why the task search misses the status filter. Someone on your team wants to ask the same question using a different model provider. Take a pencil to the steps you implemented earlier. Which ones depend on the provider?

You locate the exercise file, check permission to read it, count successful opens and decide whether to send back the result. All four happen on your computer. The provider needs a description of the tool and the arguments it accepts. It doesn't need the line number where your code opens the file.

Start at the root of the companion repository. The working directory for this chapter is ch12/start. You can compare your changes with ch12/end. On Windows, if you've been using py -3.12, substitute it for python throughout.

```sh
cd ch12/start
python lab.py check-start
```

Label two sheets of paper “Sent” and “Received.” Open edualc/probe.json and find request and response. In request, look under messages for the user’s question and under tools for the read_line declaration from Chapter 3. Decide which sheet each belongs on.

Only the first request and its reply have taken place at this point. Leave the tool result off both sheets. The model has asked for an action, but the local function hasn't received that action yet.

Type python in the chapter directory. At the interpreter prompt, enter these lines one at a time.

The single quotes belong to Python. The double quotes inside them are part of the JSON text. Before you run the third line, decide whether you could already use the name of a field to look up line in wire.

```python
import json
wire = '{"key":"line"}'
args = json.loads(wire)
print(type(wire).__name__, type(args).__name__)
print(args["key"])
print(json.loads(json.dumps(args)) == args)
```

The last line compares two Python objects. Add a space after the colon inside wire and run the comparison again. Spaces between fields can change the appearance of a JSON document without changing what you get when you read it. Comparing the original characters with the output of dumps would make an ordinary formatting change look like a change in the requested file.

Keep the object comparison. On a fresh line, enter json.loads('{"key":}'). The value on the right is missing, so the interpreter raises JSONDecodeError. Now try json.loads('[]').

The syntax is fine and the result is a list. Can you hand it to read_line? The tool needs an object with a key field. Successfully reading JSON settles only the first of those questions.

Enter exit() to get back to the terminal. Picture yourself filling in forms for two recipients. You keep one note saying “read line” until you know which form to fill out. That gets you as far as translating field names.

The reply may contain both a sentence and an action, or it may end halfway through the arguments. Your code has to decide what to do in both cases. Trace the two rounds in Figure 12.1 with a finger. Stop where the file opens and mark which side of the exchange you're on.

```figure id=12.1 src=path
Round one returns an action. Round two sends its result after the loop reads the local file.
```

A **provider adapter** sits between the loop and the transport function. Its encoder takes the model name, conversation history and tool declarations and prepares a request in the provider's format. Its decoder extracts an assistant message in the format the loop already understands.

To use another model on the same interface, a profile change often suffices. To use another message format, you need a second encoder and decoder. The gateway still owns network requests and usage accounting. You can finish both conversions and inspect the results before contacting any model.

Open edualc/protocols.py. The starting version includes working functions so you can inspect the behavior before rewriting encode_deep and decode_deep from Listing 12.1. Our internal messages already follow the DeepSeek format, so the encoder can put the history straight into messages.

Turn off thinking mode to match the conversation recorded earlier. Omit tools if the caller supplies none. On the return trip, look inside choices for the assistant message.

Check the finish reason first. A truncated string of arguments might contain the beginning of a perfectly recognizable filename. The decoder raises an error before the dispatcher has to guess how that name ends.

```listing id=12.1 file=ch12/end/edualc/protocols.py region=deepseek
```

Save the file and start a fresh interpreter. You can check the decoder without opening the search code. The following lines open the recording, select the first reply and print two pieces of information.

One tells you why the provider stopped generating. The other tells you which function the model requested and what arguments came with it. Even if both match your prediction, the tool won't produce a result until the dispatcher from Chapter 3 receives the action.

```python
import json
from pathlib import Path
from edualc.protocols import decode_deep
sample = json.loads(Path("edualc/probe.json").read_text())
choice = sample["response"]["choices"][0]
print(choice["finish_reason"])
action = decode_deep(sample["response"])["tool_calls"][0]
print(action["function"]["name"], action["function"]["arguments"])
```

Try replacing choices in your in-memory sample with a list containing one text-only reply. Use stop for finish_reason and put a suggestion in the content of message. Pass that object to decode_deep.

Without tool_calls, the loop follows the text branch you built in Chapter 4. A sentence suggesting that someone read the file has no authority to open it. Exit the interpreter and leave the recording on disk intact. You'll use its original identifier later.

## 12.2 Where does the other provider put the same tool result?

Cover the bottom half of Figure 12.2. On the DeepSeek side the arguments travel inside a string named function.arguments. On the Anthropic side a tool_use block carries an object under input. Write “read line” on both sheets.

Uncover the results and fill in the action identifier on each sheet. Four sets of fields describe one action and its result in two formats. The provider can assign the identifier. Your adapter must preserve the one it receives.

```figure id=12.2 src=blocks
Follow one action through two formats. Its result carries the ID in tool_call_id or tool_use_id.
```

Suppose the model also says “I'll take a look.” That sentence arrives in the same reply as the requested action. DeepSeek keeps the prose and tool_calls in separate fields. Anthropic puts a text block and a tool_use block in the content list of one assistant message.

The result then goes in a tool_result block in a user message. Here user identifies the side bringing material back to the model. Nobody had to sit at a keyboard and retype the contents of a file.

Use Listing 12.2 to write blocks. Work with just one internal message at a time and return a role and a list of blocks. Wrap the ordinary user's question in a text block too.

If a message has no prose, start parts as an empty list. Otherwise a message carrying only an action would gain an empty text block on the way out. Handle a tool result in its own branch before trying to extract ordinary message content.

```listing id=12.2 file=ch12/end/edualc/protocols.py region=history
```

Try an identifier of your own at the interpreter prompt. This time you're constructing a result by hand. The word example in its content comes from your keyboard. When you go back to the original command, the dispatcher will still have to obtain the actual file contents.

```python
from edualc.protocols import blocks
receipt = dict(role="tool", tool_call_id="paper-7", content="example")
role, parts = blocks(receipt)
print(role, parts[0]["type"], parts[0]["tool_use_id"])
```

Write down another read with exactly the same function name and give it the identifier paper-8. If the results come back in reverse order, what connects each one to the correct request? The function names are identical.

Only the identifiers distinguish them. If a call has no identifier, the dispatcher must reject the entire group before performing even the first valid read. Inventing an identifier in the adapter would leave the next request referring to a call the provider has never seen.

Listing 12.3 combines the individual conversions into a request. The system instruction goes at the top level, outside the regular Messages history. Two consecutive tool results can share a single user message.

In the tool declaration, move the argument constraints from parameters to input_schema. Then read decode_other in the opposite direction. For each action it turns input into the JSON text an internal call requires and preserves the identifier.

It also collects ordinary text. This exercise handles text, tool actions and tool results. An unexpected reply block stops the decoder.

```listing id=12.3 file=ch12/end/edualc/protocols.py region=anthropic
```

Build the listing in two passes if you like. Start with an ordinary user message and a system instruction. Inspect the resulting dictionary. Can you find system at the top level and just one entry in messages?

Then add the previous action and its result. A failure that appears only on round two is a reason to look first at those two additions. Success on round one covers the question, instructions and declaration. Nothing on that round exercises the return path for a tool result.

Save your changes and use exit() to leave the old interpreter. Start Python again.

Enter the next snippets in the same session. Use the identifier from your sheet when you build the action and its result. That way you can predict the pairing even if a later recording uses a different identifier.

```python
from edualc.protocols import encode_other
from edualc.tools import TOOLS
messages = [
    dict(role="system", content="Inspect only the exercise."),
    dict(role="user", content="Read line."),
]
first = encode_other("offline-sample", messages, TOOLS)
print(first["system"])
print([item["role"] for item in first["messages"]])
print(first["tools"][0]["input_schema"]["required"])
```

The first print extracts the separate system instruction. If the second still lists system, find the continue after the encoder processes the instruction.

The third starts at the tools list, picks the first declaration and follows the input schema to its required fields. Those fields tell the model which argument to provide. Reading a declaration reveals nothing about the current contents of the search program.

Next construct an assistant message with both a sentence and an action. Keep the sentence for your first pass through both rounds. Later you'll remove it and see where the action ends up.

```python
action = dict(id="paper-7", type="function", function={
    "name": "read_line", "arguments": '{"key":"line"}',
})
messages.append(dict(role="assistant", content="Reading.", tool_calls=[action]))
messages.append(dict(role="tool", tool_call_id="paper-7",
                     content="sample result"))
second = encode_other("offline-sample", messages, TOOLS)
for item in second["messages"]:
    print(item["role"], [part["type"] for part in item["content"]])

```

A blank line ends the indented loop in the interpreter. Draw one row per output line, with the role on the left and the block types in order on the right. Remove the sentence from the middle message and encode again.

The tool_use block moves from second to first. A decoder that always looks in the second position would lose a valid action just because the model omitted a sentence. Inspect the type of each block as you iterate.

Try an incomplete reply separately. Enter the following lines one at a time.

The second ends in an exception. The caller now has a specific failure to investigate. An empty assistant message would leave open the question of whether the provider simply had nothing to say.

```python
from edualc.protocols import decode_other
decode_other(dict(stop_reason="max_tokens", content=[]))
```

Change the stop reason to end_turn and supply a content list with one text block. Inspect the value returned by decode_other.

Could you establish from this dictionary alone that the requested file opened successfully? Only the local loop observes the read. Enter exit() to leave the interpreter.

There are two meanings of “finished” here. A stop_reason of tool_use ends the model's current turn while it waits for the tool. An end_turn lets you inspect the prose.

If there was no successful read earlier, even a convincing conclusion still rates as unverified. A truncated sentence can't serve as a completed answer either. The provider defines the protocol values. The application decides what evidence the answer rests on. [Anthropic tool calls](https://platform.claude.com/docs/en/agents-and-tools/tool-use/handle-tool-calls) · [DeepSeek tool calls](https://api-docs.deepseek.com/guides/tool_calls/)

## 12.3 Choose the destination before looking up the credential

Write down the two hostnames. Imagine preparing a request header with your DeepSeek credential and changing only the address when someone selects another provider. Which host would receive that credential?

Select the profile first. Use it to look up the hostname, the credential name and the conversion functions together. Follow the selection through Figure 12.3. The two credential values you'll pass to the transport in this exercise are labels you make up yourself.

```figure id=12.3 src=boundary
Each profile selects its own host and credential. Selecting a profile sends no question.
```

In Listing 12.4, adapter returns reply. Its caller still supplies messages and tools, just as the run function in Chapter 4 expects. The closure remembers the selected profile and transport.

You can pass a different reply into the same loop when you change protocols. If this exercise requires tools and the profile supports only text, the adapter returns a local suggestion. It has no evidence from a file and doesn't invoke the transport.

```listing id=12.4 file=ch12/end/edualc/providers.py region=profiles
```

Inspect the transport in Listing 12.5. The first DeepSeek action comes from the live exchange previously recorded in probe.json. The short acknowledgement on the second round is a hand-built sample. Both rounds for the other protocol use hand-built samples, so you can change the identifiers freely.

Both routes use the same loop and open taskflow/search.py. A callback after a successful read supplies the count. The acknowledgement tells you the sample received a result. It gives you no evidence about how a live model would diagnose the search problem.

```listing id=12.5 file=ch12/end/edualc/providers.py region=fixture
```

Run these commands in the chapter directory. The first compares the two tasks side by side.

The second checks cases including bad arguments, missing identifiers and a text-only profile. To try the finished example first, open another terminal and enter ch12/end from the repository root. Check that taskflow/search.py is present there too.

```sh
python lab.py demo
python test_providers.py
```

```output trace=demo.json
```

Read the reads field first. A value of one counts one successful file open during that task. How many model replies did it take?

The action arrived on the first round and the prose on the second. Each dot in the next result represents one local check. Run python -m unittest -v test_providers to see the individual names.

```output trace=check.json
```

To locate a failure, change sample-1 to an empty string in your copy of the hand-built sample. Keep the tool name and arguments. Run `python lab.py demo` again.

The other profile should now produce zero reads. Start with the action identifier when you investigate. Restore it, then change line in the arguments to an unregistered file key.

The dispatcher can now issue an error result with a valid identifier. The read count is still zero, but you can distinguish this case from rejection of an entire group with a missing identifier. Restore the sample and run python lab.py test.

Try the command from Chapter 5 with the default offline configuration. Run python -m edualc --learn. Enter /model and record the current profile.

Enter /model other and query /model again. Without an enabled second provider, the previous selection should remain in place. Check the selection, then enter /exit to return to the terminal. Accepting a hand-built sample locally doesn't give the terminal access to a second account.

The companion terminal doesn't implement a live switch to the second provider. In this exercise ANTHROPIC_API_KEY is a string used to index the dictionary of fake credentials you pass into the adapter. The code doesn't obtain its value from the environment. You can test the refusal and both offline protocols without opening an account or editing an environment file.

### Can you recover the first action from the second request?

Start python in the chapter directory. Replace the transport temporarily with a recorder. Whenever it receives a request, it keeps a copy and passes the original to the sample function.

You'll then be able to inspect the first request after the whole task has ended. Think about what would happen if you saved only a reference to the history. When the loop appends the result to that list, an earlier reference could show the new entry too. Use deepcopy to preserve what the recorder saw at the instant it received each request.

```python
from copy import deepcopy
from edualc.providers import adapter, fixture
from edualc.loop import run
sent = []
sample = fixture("other")
def capture(host, key, body):
    sent.append(deepcopy(body))
    return sample(host, key, body)

reply = adapter("other", "offline-sample",
                {"ANTHROPIC_API_KEY": "paper"}, capture)
result = run("Read the search function.", reply, event=lambda row: None)
```

Enter a blank line after the function definition. Before printing any part of sent, draw three columns on your sheet.

Label them round, role of last message and type of last block. Predict whether the roles on the two rows will match. Run the following loop, ending it with a blank line.

```python
for number, body in enumerate(sent, 1):
    last = body["messages"][-1]
    print(number, last["role"], last["content"][-1]["type"])

```

Why can't the role alone distinguish the rounds? First the user asks a question, then the program brings back file contents. Both are materials supplied by the application to the model.

The final block on the second round identifies itself as a tool result, distinguishing it from a sentence someone just typed. Draw an arrow from that block to the assistant message immediately before it in the same request. You can follow that arrow back to the action that caused the read.

```python
history = sent[1]["messages"]
action = history[-2]["content"][-1]
receipt = history[-1]["content"][-1]
print(action["type"], receipt["type"])
print(action["id"] == receipt["tool_use_id"])
print(result[2])
```

These checks take their evidence from three places. The types locate the action and result. Equal identifiers connect the two.

The successful read count comes from execution on your computer. Even an error result for an unknown file key can carry a matching identifier. Conversely, a successful file open doesn't show that the contents reached the model. If you decline to send them, the loop stops at the confirmation step.

Keep both requests in memory and make a separate copy of the history from the second one. Change only the result identifier in the copy and repeat the pairing exercise. None of the next lines calls reply or run. Predict the number of transmissions and file opens this change will add.

```python
changed = deepcopy(history)
changed[-1]["content"][-1]["tool_use_id"] = "paper-mismatch"
print(changed[-2]["content"][-1]["id"] ==
      changed[-1]["content"][-1]["tool_use_id"])
print(action["id"] == receipt["tool_use_id"])
print(len(sent))
```

Write down the results of the two comparisons side by side. If the original pairing changed too, check whether you copied the contents or simply gave the list a second name.

You have inspected a request that was already assembled. The provider never received the mismatched identifier, so this experiment can't tell you how the live service would report it. Both replies in your terminal came from the sample you selected.

Reconstruct round one on paper. Cover round two and inspect the system instruction, the question and the declaration. Where is the identifier for the upcoming action?

It first appears in the reply. Now uncover only the final result in round two. It gives you an identifier and content, but which file key was requested?

For that, uncover the assistant action and look at its input. Circle those two places. You now know which adjacent messages you'll want to keep when debugging a second request. Leave the interpreter with exit().

Repeat the capture with the other protocol. Restart Python and enter the recorder again with three changes. Select deepseek for both the fixture and the adapter.

Use DEEPSEEK_API_KEY as the dictionary key, keeping paper as its value. Use the same question so both runs ask for the same work. Stop once you have result. Before copying the expressions you used to index content blocks, inspect the shape of this request.

List the roles in messages from the second request. Circle the final tool role and find tool_calls in the preceding assistant message. Copy tool_call_id from the result into the left column and the action's id into the right.

Compare the complete strings in Python after inspecting them by eye. Long identifiers can differ only at the end. If you see the paper-7 you invented earlier, check whether you're inspecting variables left over from the previous exercise.

Lay the two tables side by side. Which column can you compare across runs? Both successful read counts refer to the same requested task.

The identifiers, however, have meaning within their own conversations. Check that the action and result match within each run. Testing for equal identifiers between providers would reject two perfectly good pairings.

### Close the book and reconstruct two results

On a blank sheet write down two calls with the same name and different identifiers. Put the results in reverse order and recover their original order by identifier. Using the function name as a dictionary key would lose the distinction between the calls.

Try a duplicate identifier, then one that never appeared. Decide which errors you can detect during pairing before any file read. Work through your own version before opening solutions/ch12_ex1.py. Use the same loop to observe actual reads.

Now give each profile a different fake credential in a hand-written dictionary. Have the capture function record the destination and the fake value it receives. Reverse the order in which you select the profiles and check the resulting list.

If you used the same value twice, a swapped credential could pass the test. See solutions/ch12_ex2.py. Keep actual credentials out of assertions and output. Run the following from the repository root.

```sh
python solutions/ch12_ex1.py
python solutions/ch12_ex2.py
python -m unittest discover -s tests -p test_ch12_solutions.py
```

The first exercise makes two calls with the same name and different identifiers. It really reads twice. Reversing results, restoring their order by identifier and encoding them once for each protocol should add no reads.

The solution prints the identifiers for both formats before printing the count. The demo asked for one read per run. The exercise supplied two calls. Let the input determine the count instead of baking either number into the loop.

For the second exercise, look for two different hosts and two different fake values. In your own copy, change the credential name registered in the second profile to the name from the first. Predict which assertion will fail first.

Restore the setting and rerun the last command. If your deliberate change never affected a test, check which code the test imported. The supplied solutions load ch12/end.

Cover the last row of Figure 12.4 and explain where you would check three separate claims. Has the current reply ended?

Did the file open? Is a live account usable? In the next chapter you'll put the code into a clean environment to see whether Python can still find these modules once you leave the source directory.

```figure id=12.4 src=cheat-sheet
Select a profile, receive an action, return the result and inspect the evidence.
```
