## 2.1 Why does a search find a finished task?

Search for login in the example from Chapter 1. You get T1 Login timeout and T2 Login button. T1 is already done.

Suppose you ask why both tasks appear, then ask which of those belongs on your open list. Where does the second answer get the task IDs? Your follow-up supplies neither one.

Open a fresh system terminal and enter the extracted folder named `ch02/start`. Look for `lab.py` beside the `edualc` folder. Use the Python command that worked in Chapter 1. Wherever you see `python` below, you can continue using `python3.12` or `py -3.12`.

```sh
python lab.py check-start
python lab.py demo
```

Check the chapter number on the first command. The second opens two saved exchanges without a network connection. Read just the first one for now. In its request, find the last field named `content`. Underline the two titles, their states and the word they both match.

Follow the response into its list of choices. Open the first choice, then its message, then the content of that message. Compare the answer with the facts you underlined. The answer mentions tags. Both titles contain Login, but the question says nothing about a tag on either task.

Write “tags?” beside the answer. Leave room to add a filename and a line of code when you can check how the search works. The recording lets you establish what the assistant said. You will need to examine TaskFlow itself to establish whether tags play a part.

The following card comes from the replay. The replay command reads the saved usage figures and prints the card. The chat program displays the text of the first answer. Read the model name before looking at the three counts underneath it.

```output trace=turn-1.json
```

Input counts material sent to the service. Output counts material it generated. Add the two to check Total. The provider measures both in tokens, units that can cover just part of an English word. Counting words in the printed answer will give you a different measure.

This exchange was recorded on December 22, 2026, Beijing time. A **chat model** is a program that generates a reply from the messages you supply. DeepSeek provides the service. The request names the model in its model field, and the recording lets you check which model returned the answer.

You can send both questions to the same provider. If the second request contains only “Which of those is still open?”, the provider name supplies no task states. You will build the part of the program that puts the earlier words within reach of the second call.

A **gateway** accepts your request, checks the spending limit, asks for confirmation and forwards the request to the provider. It returns the result and accounts for the call. In this project the gateway is a Python module on your computer. You need no separate server to run it, and reading a saved exchange requires no live delivery.

Open `edualc/chat.py`. Keep the startup code at the bottom of the file. Replace only the two functions named `reply` and `dialogue` with Listing 2.1. The startup code supplies a function called `ask`. On an ordinary run it points to the reply function you just wrote.

```listing id=2.1 file=ch02/end/steps.py region=fixed
```

```sh
python -m edualc.chat
```

At `First question:`, type a question containing T1 and press Enter. After the program exits, run it again with T9 in place of T1. Compare the two answers word for word. Follow the new question from the input prompt into the list passed to the function.

Where could changing the task number have changed the answer? Input accepted the new text, and the dialogue passed it along. The reply function returns the quoted text immediately. It never opens the list. Keep the working input and output while you change what travels between them.

## 2.2 Put the follow-up after the answer

Write “Explain TaskFlow search in one sentence” on a slip of paper. On another, write “Why did searching for login find T1?” Swap their positions. You can still tell which one gives a writing rule and which asks about a particular result. Label each slip so the receiving program can tell them apart too.

A **message** holds one contribution to the conversation. Its content field contains the words. Its **role** identifies the speaker or purpose of that contribution. A system message gives instructions, a user message carries the question and an assistant message can carry an earlier reply.

You can fill in those fields yourself in a local exercise. Writing assistant on a message identifies its place in the exchange. It gives the message no authority to open a file. Look at Figure 2.1 and decide which field can change when the same person asks a different question.

```figure id=2.1 src=roles
Cover the field names. Which value tells you who spoke, and which value contains the question?
```

Find `build_messages` in the chat file and replace its placeholder implementation with Listing 2.2. The square brackets surround an ordered list. Each pair of braces encloses a dictionary for one message. You use a position to select a member of a list and a field name to select a value inside a dictionary.

```listing id=2.2 file=ch02/end/edualc/chat.py region=messages
```

Read the user message aloud as if you were entering the question yourself. The variable named question stands for what you typed. Put quotes around the variable name and every reader sends the English word “question.” Keep quotes around the field name, which stays the same for every reader.

Save your changes. Stay in the directory containing the lab script and run the command below. At the first prompt, describe two tasks of your own and give each a state. At the second, ask only “Which of those still needs doing?”

```sh
python lab.py inspect
```

Between your two entries, the program places the sentence `Local example reply.` in the conversation. This is a teaching sample written in advance. It reserves the position where a real first answer will go. You can examine the transfer even if you have no provider account.

This process calls the function you wrote. It then uses the list's append operation to add an assistant message and a user message at the end. Read the four roles from top to bottom. You should find the rule, your first question, the sample first reply and your follow-up in that order.

Point to the message that gives “those” a meaning. Cover it with your hand. The sample sentence has no task IDs, and the rule gives no task states. Someone reading only the visible messages would have to ask you what you meant by “those.”

Run inspect again. It asks for a first question even though you can still look back to see the previous one. Ending the earlier Python process also ended the life of its list. The terminal can display old text without giving that text to a new process.

Try keeping the follow-up exactly the same while changing the task names. Before you read the new list, predict which message will differ. Check the content of each entry. This command lets you edit and inspect the material intended for a call without asking a model to judge it.

## 2.3 Send one question and read the reply

An **application programming interface** (API) specifies how programs communicate. For this exercise, it tells you where to put the model name and messages, and where to look for a reply or an error. Your code builds the request dictionary and reads the response. The gateway uses the credential to contact the provider. [DeepSeek's first API call](https://api-docs.deepseek.com/)

Start at the local program in Figure 2.2. If the model name looks wrong, first check what the local gateway expects in the request. If the outgoing content looks right and the program cannot find the reply, trace the response dictionary back along the return path.

```figure id=2.2 src=route
Follow a request to the provider and the reply back to your program. Reading a saved record skips the remote step.
```

For replay alone, go straight to Listing 2.3. For a live call, work in the current `ch02/start` directory. If you already have an `.env` file there, open it and skip the copy command. On macOS or Linux, make a new copy with the following command.

```sh
cp .env.example .env
```

In Windows PowerShell, use this command instead.

```powershell
Copy-Item .env.example .env
```

Open the copy in your editor. Enter your credential only in `DEEPSEEK_API_KEY`. It identifies the account responsible for the call. Keep it out of questions, source files and screenshots. Set `EDUALC_MODEL` to `deepseek-flash`, the model supported by this chapter's gateway.

Enter a positive dollar amount in `EDUALC_MAX_COST_USD`. For example, `0.10` shows the format. Choose the limit for this run yourself. The limit applies to one local process. It cannot include spending from another program on the same account or from an earlier run.

```sh
python lab.py check-config
```

This command checks the local settings and looks for pricing information for the model you named. Your credential stays on your computer. If the program asks you to check three fields, verify the filename first. An editor may have saved it as `.env.txt`. Then check that the file sits in the directory where you ran the command.

Implement `make_payload` in the chat file. Building a dictionary sends nothing.

Setting stream to false asks for a complete reply in one response. The recorded request disables thinking mode so you can concentrate on the message text. Both are settings for this service. [DeepSeek thinking mode](https://api-docs.deepseek.com/guides/thinking_mode/)

```listing id=2.3 file=ch02/end/edualc/chat.py region=payload
```

The response is another dictionary with a different shape. Look for an error first. On success, look for the choices list. Even a response with that field can contain an empty list. Listing 2.4 checks both conditions before it tries to read the first item.

```listing id=2.4 file=ch02/end/edualc/chat.py region=parse
```

Raising a value error hands an explanation back to the startup code, which prints it and ends the exercise. Otherwise an error explanation could slip into the next request as if it were the assistant's answer. On success, position zero selects the first choice. Inside its message, content holds the words you can print.

Stop if the content is empty or consists only of whitespace. Next chapter you will meet a response with empty text and a separate request to use a tool. For today's text conversation you need an answer you can carry into the next call.

Replace the fixed reply from Section 2.1 with Listing 2.5. The import at the top of the supplied file brings in the gateway from the same package. The gateway knows the configured model. The feature name `chat` goes into the usage record.

```listing id=2.5 file=ch02/end/edualc/chat.py region=reply
```

Return to the dialogue in Listing 2.1. On its last line, change the argument passed to ask from `[question]` to `build_messages(question)`. The rule and the speaker labels now travel with the first question. Start offline and enter the English question exactly as printed, including its capital letters and question mark.

```sh
python -m edualc.chat --replay
```

```text
T1 Login timeout is done. T2 Login button is open. Both match login. Why?
```

Replay compares the assembled request with the recording before it hands back a stored reply. Run it again and change T2 to T3. The message `Recording mismatch` tells you that this input has no matching answer in that recording. You can repeat this comparison without contacting the provider.

When you are ready for a live call, run the next command. You can use two tasks of your own or ask a different question about search.

```sh
python -m edualc.chat --live
```

The archived request shows the dictionary the chat program handed to the gateway. Before delivery the gateway adds `max_tokens=512` to limit the length of the answer. You will see that extra field in the outgoing preview. The credential goes in the authorization header, outside the message body.

Read the destination, model, spending limit and text in the preview. Type `yes` only when you approve that call. When the answer comes back, read it, then open `.edualc/usage.jsonl` in the current directory. Each line represents one call. Find the input and output counts on that line.

The field `peak_usd` estimates cost using the peak uncached rate. The provider's bill gives the account charge. Before each call the gateway reserves $0.0105. If the estimated spending so far plus that reservation exceeds your limit, the gateway stops before sending.

A refusal from the provider also leaves you without a first answer. Check where the operation stopped. A local budget message means the provider never got this request. A remote error means you reached the service and received an error in response.

## 2.4 Carry the first reply into a second request

Replace the three lines of your current dialogue with Listing 2.6. Give the first return value the name `first`. Print it for the person at the keyboard and put the same words into the list. Leave the sample text from inspect in the teaching exercise where it belongs.

```listing id=2.6 file=ch02/end/edualc/chat.py region=dialogue
```

```figure id=2.3 src=history
Cover the bottom two rows to see the first request. Uncover them and identify the speaker and content added at each step.
```

Use Figure 2.3 to follow the list.

Cover the final print statement and follow the remaining code. At the first call the list holds only the rule and opening question. The first append has to wait until the answer exists.

The second waits for your follow-up. Uncover the print statement. The call now receives four messages, including three contributions from you and the assistant.

Restart replay in the system terminal.

```sh
python -m edualc.chat --replay
```

Enter only the first line below. Wait for the answer and the Follow-up prompt before entering the second line. The word “those” points back to the tasks without repeating either ID.

```text
T1 Login timeout is done. T2 Login button is open. Both match login. Why?
Which of those belongs in my open list?
```

Find the task selected in the second answer. Check its state against the opening question. The new input includes the entire first reply as well as the follow-up. Input rises from 34 to 89. The difference alone cannot tell you how many units belong to each added message.

```output trace=turn-2.json
```

Find the second `Recorded request` in the terminal. Work backward from the follow-up to the nearest assistant message. Compare it word for word with the first reply on screen. Go back one more message to find T1 and T2. You have checked both the reference and the reply using only local files.

To try different tasks, use inspect first. For an authorized live exercise, ask the model to suggest search words for two titles you choose. Then ask “Which of those belongs on my open list? Tell me if you need their states.” Check which states appear in the second preview before judging the answer.

Restarting `python -m edualc.chat --live` starts a fresh budget count. Within one process each question triggers its own $0.0105 reservation check, preview and confirmation with `yes`. Approving the first delivery leaves you free to decline the second. Replay and the configuration check incur no model charges.

On a printed copy of the inspect output, cross out the first question and first reply. Which remaining characters identify what “those” refers to? Even if a reader guessed T1 and T2, you could find no sentence giving those IDs in the remaining input. Use the request to check the history.

Run the chapter check from your starting folder. The script supplies two different teaching texts in place of network replies. It records the assembled requests so it can check whether the unexpected first reply reached the second request.

```sh
python lab.py test
```

Hard-code `Local example reply.` at the first append and you can still count four messages. The check fails because the text differs. If a live first call succeeds and the second stops at the budget check, expect only one usage entry. A call stopped before sending produces no second record.

An unknown usage entry means a request went out and the service did not report usage. The gateway stops subsequent requests when it cannot account for the earlier one. Restarting clears the local count. It leaves charges already incurred on the account.

### Compare the requests side by side

Suppose you save the first list under the name first, then print both lists after asking the follow-up. Both show four entries. Did the first request somehow include words you had yet to type? Try this offline in `ch02/end`. Start Python there and enter one line at a time.

```python
from edualc.chat import build_messages
thread = build_messages("Is X1 open?")
first = thread
thread.append({"role": "assistant", "content": "Unknown."})
thread.append({"role": "user", "content": "What about X2?"})
print(len(first), len(thread))
```

Both lengths are 4. Imagine sticking two labels on one sheet of paper. Adding two lines to the sheet changes what you see through either label. Assigning a list to another name gives both names access to the same list. The name you assigned earlier retains no record of its original length.

Repeat the experiment. Build the thread again on the second line and replace the third line with the following assignment. Then append the same two messages. Predict which list will have two fewer entries before printing their lengths.

```python
first = list(thread)
```

This time you have a new outer list containing the two existing messages. Appending to the original list leaves the other list at its earlier length. That lets you check whether a follow-up appeared too soon. Now try changing the words inside a message that both lists already contain.

```python
thread[1]["content"] = "Was X1 closed?"
print(first[1]["content"])
```

The second entry in each list points to the same dictionary. You copied the seating chart, and the same person still occupies that seat on both charts. Change the person's name badge and either chart leads you to the new badge. The copy protected the number of seats alone.

If you only need to check whether you sent the follow-up early, print the count immediately before sending. If you suspect someone changed a task ID, the count cannot help. For these fictional tasks, save the permitted roles and texts in fresh dictionaries before changing a question.

```python
saved = [{"role": m["role"], "content": m["content"]} for m in thread]
thread[1]["content"] = "Is X3 open?"
print(saved[1]["content"])
print(thread[1]["content"])
```

Read the loop on the right of the first line before tackling the brackets. It takes one message at a time and calls it m. The expression on the left copies its current role and text into a new dictionary. The outer brackets collect those dictionaries in order.

Today's content contains only strings. Nested lists would require another look inside.

By the time the first call returns, the provider has received the request as it stood when you sent it. Appending a question later changes what you can inspect locally. When two printouts look identical, check whether you printed each at send time or printed both after the second question.

Try a task ID of your own in place of X1. For the second question ask only “Is it still open?” Find the first mention of the ID in your saved messages. Cover that message and give the rest to someone who missed the opening question. What would they need to ask you? Enter `exit()` to leave Python.

### How much input did the second question use?

The recorded inputs were 34 and 89. Subtracting gives 55, the difference between the lengths of two requests. The second request still contains the instructions, opening question, first answer and follow-up. Add the two reported counts to get 123 input tokens across both calls. The first answer counted as output once and later occupied space in the input.

Try writing a shorter standalone second question on paper. Cover the opening exchange and add the IDs and states needed to resolve the pronoun. Could another reader now answer it? A standalone question might be shorter than the full history, or longer if you add many conditions. You have no provider count for that unsent version.

## 2.5 Can the model name a file on your computer?

Switch from the finished example back to `ch02/start`. Open the practice directories `name-a` and `name-b` in your file manager, one at a time. Leave their contents as supplied.

One stores tasks in `tasks.txt`. The other uses `backlog.txt`. Close both directory windows.

Stay in the same starting directory for both runs of `python lab.py inspect`. Each time, ask “Which file here contains the tasks?” Follow up with “Give me the filename.” Keep the paths and directory names out of both questions. You changed which file you looked at while keeping the program's inputs fixed.

Put the two printed lists side by side. Start with the rule and compare the messages in order through the follow-up. The filenames differ on disk, yet the request lists match in every position. Neither supplies the local path. The program has shown you the same material for two different correct answers.

Suppose the model guesses a common filename. Even a correct guess would leave you without evidence that it opened a file. If you give the name in your first question, then ask for it in your second, you can check whether the program carried your words forward. Reading the supplied name requires no access to your directory.

Return to the question mark you wrote beside “tags.” You can now locate exactly where that word entered the recorded exchange. Look for it in the rule, in the first user question and in the assistant's response. Which of those entries could you cite as evidence of how the search code selects tasks?

You still need local evidence for the search condition. In the next chapter you will give the assistant a way to request an explicit action such as reading a line. Your chat program already has a place to receive a response. The remaining problem is what it should do with a response that requests an action.

Use Figure 2.4 to plan a run with two task names that never appeared in the book. You want to inspect the assembled question first and get a fresh reply afterward. Pick the two rows you would use and explain what you expect to see before you approve delivery.

```figure id=2.4 src=cheat-sheet
Which row can produce a fresh reply? Which checks the transfer of the first answer without a credential?
```

For a different constraint, suppose you have only the saved recording and want to check whether you typed the original follow-up exactly. Trace the replay row. A mismatch after seeing the recorded first answer tells you which request matched before the run stopped. Compare the second request with its recording at that point.

Stay in `ch02/start` for the exercises and quiz. If you still see Python's interactive prompt, enter `exit()` first. Save the chat program you wrote. When the next response contains no spoken words and instead asks to open a file, which check in your current program will it reach?
