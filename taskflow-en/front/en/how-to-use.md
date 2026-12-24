If you can read a Python function that uses conditions, lists and dictionaries, you can start here. Chapter 1 walks you through your first run even if you've never opened a terminal.

## Get a working copy

Open the [companion repository](https://github.com/airplanecraft/books-edualc/tree/taskflow). Check that the branch selector says taskflow. Choose Code, then Download ZIP. Extract the archive once for all fourteen chapters.

In books-edualc-taskflow, open ch01. Work in start. Use end to check your work. Keep the ZIP so you can extract a fresh copy into another folder without losing your experiments.

Keep a piece of paper nearby. Before a run, write down which task IDs you expect and what you think the model will see. If the run surprises you, mark the first point where your prediction went wrong. Save that note for the next chapter.

The examples were tested on macOS with Python 3.12.12. Some local output was first captured on Python 3.11.9 and checked again on 3.12.12. The Windows and Linux instructions are included for reference. Live recordings used deepseek-flash with thinking disabled. Chapter 12 tests the second provider with a local stand-in.

## Who answered?

- **script** runs a local program with fixed rules. Change a file and the program can read the new contents.
- **replay** retrieves a saved model response. It can show you what happened on that run. It can't answer a new question.
- **live** sends a new request to a model service. Chapter 2 shows you how to inspect the destination and the data first. Use fictional practice data. Proceed only if you have your own key, accept the cost and choose to send the request.

You can write the same core functions and finish the local exercises without a key. If you decide to try a live run later, start with the first request in Chapter 2.

A bent arrow at the start of a line in an output box means a long line wrapped in print. Leave the arrow out when typing.

## Choose a starting point

Have ten minutes? Change the status of one task in Chapter 1. Comfortable with Python? Inspect the message list in Chapter 2 and work out what goes into the second request. If you've used tool calls, cover up the loop in Chapter 4 and try writing it from the tool result you built in Chapter 3.

Each chapter ends with two hands-on exercises. The solutions folder in the repository contains reference implementations. You'll find the quiz answers and explanations at the back of the book.

## Pick up where you left off

For editing practice, start with Chapter 8. Make one change by hand in a copy of ch08, then ask the assistant to do the same job. For a test that can fool you, compare old and fixed in ch09. To install Edualc, begin with Chapter 13 and keep your installation record for Chapter 14.

Change directories between chapters. Leave yesterday's draft where it is. Each new start folder includes what you need. If a command fails, check your current directory first. Compare it with end for that chapter. In Chapter 14 you'll deliver a file yourself. Save end until you've tried the assignment.

Work in practice copies you've inspected. A test command runs the Python code it loads. Even if the assistant can run only one test command, check which files that command will execute. Keep your work projects and account settings outside the practice folders.
