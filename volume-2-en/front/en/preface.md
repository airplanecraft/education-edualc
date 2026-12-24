On Monday morning you ask the terminal which tasks the API team can start. It lists two. You open the board your colleague just sent over. There's one card in the Ready column.

Two coding assistants worked on TaskFlow yesterday. One edited the terminal view. The other edited the board. You ask each of them for the results of its last test run.

Both passed.

Which would you do first? Run the board tests again, or ask each assistant to name the project it just checked?

I'd ask for the project names. So far, the only reason I have to suspect the board is that I opened it second.

## Two programs on your desk

You'll build a coding assistant called **Edualc**. The program it edits is **TaskFlow**, a small task manager. You'll spend time on both sides of the conversation.

When you give Edualc a job, you'd like it to remember where you left off yesterday. When you write the code that brings the job back, you have a harder decision to make. You approved a change yesterday. A colleague has edited the file since then. What should happen to your approval?

I chose a task list small enough that you can work out the answer to a question like “What's ready?” on paper. Keep that scrap of paper. In Chapter 12 we'll put the terminal and the board side by side again. You'll need a way to judge them even if they agree.

## Where you'll pick up the work

Volume I connected a model to tools on your computer. This volume starts with a working example. You can start here with the supplied files, even if you've never used a coding assistant.

You'll write the parts that let Edualc come back to an unfinished job and divide work between two assistants. Try stopping them after one has edited a file while the other is still waiting for permission. When you reopen the terminal, can you tell which one needs a test and which one needs your answer?

Eventually you'll install your own build in a clean environment. Another team will ask you for a list it can read in the terminal and a board it can open in a browser. The team will try your work on tasks you haven't seen. That's when you'll get another chance to answer Monday's question.

I borrowed an idea from [mini-swe-agent](https://github.com/SWE-agent/mini-swe-agent). Keep the loop short enough to follow one decision at a time. Edualc has its own implementation and TaskFlow exercises.

The experiments use small, trusted practice projects. We won't train a model or build a service that safely runs strangers' code. If you just want to know which of two cards to pick up today, you can run TaskFlow directly. Building Edualc is for the day you want to change how TaskFlow works.

Eric W
