On Monday morning you open TaskFlow, your team's task tracker, and search for login. There it is again. Login timeout. You closed it yesterday.

Did TaskFlow save your change? Or did the search pick up a closed task? A chat model can suggest both explanations. You want it to check the code. When the model says, "Let me read the file," who opens it?

You'll write the Python program that does. Its name is Edualc. You build Edualc, and Edualc helps you fix TaskFlow.

By Chapter 4 you can hide a word of your own in a file and ask Edualc to find it. You'll be able to follow that word all the way from your disk to the answer on your screen. Try changing it and asking again.

Once you give the assistant permission to edit, a harder question comes up. Would you hand the result to a colleague? In Chapter 9 you'll write a broken fix that passes a simple check. You'll then design a test that catches it.

This is the first of two volumes. By the end of this one you'll have an installable command-line assistant that can find code, propose a change, wait for approval, edit a file and run tests. For your last assignment, you'll use it to add a feature to TaskFlow. Your colleague wants today's work in priority order. Can they get that list after you close the assistant?

Volume II will pick up with two assistants working on separate tasks. If your computer restarts just after one of them writes a file, where should you resume in the morning?

The [mini-swe-agent project](https://github.com/SWE-agent/mini-swe-agent) inspired me to keep the control loop short. The model proposes an action. Your program decides whether to carry it out. I designed the TaskFlow experiments and wrote the implementation independently.

Eric W
