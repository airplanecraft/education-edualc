# Building a Coding Agent from Scratch, Volume II
## Memory, Tools, and Parallel Agents

Choose the PDF for fixed pages or the EPUB for adjustable type. Both contain all 14 chapters. You can start with this volume. Edualc is the assistant you build. TaskFlow is the task tracker it edits.

## Your first run

Extract `books-edualc-2.zip` into a writable folder. Keep the entire folder together. Open a terminal in `books-edualc-2/ch01/start`. Use Python 3.12. If your interpreter is called `python3.12`, use that name in place of `python`.

```sh
python --version
python lab.py check-start
python lab.py demo 1.2
```

Check the Web list. T5 and T8 are both open. Only T5 is ready. The demo prints the path to a local board you can open in your browser.

Work in each chapter's `start` folder. Use `end` to compare a finished example. Keep the parts you save in Chapters 1–12. In Chapter 13 you assemble them into an installable assistant. Chapter 14 gives you a new team and an independent acceptance test.

## After Chapter 12

In the supplied code ZIP, open DISPATCH.md. From the companion root run
`python dispatch.py replay` to rebuild both worktrees and verify the recorded
model edits against the real CLI and HTML. This supplement uses the expanded
tag below. All chapter exercises from the original printed tag remain intact.

## Tools and costs

A model account is optional. Chapter 7 explains the MCP dependency. Installing it may require a connection. Git is needed for Chapter 9 onward. On Windows, start in WSL and keep your project, both terminals and tools there. Replaying the included model recordings makes no new model calls. Live requests may incur charges.

The command guide follows the book section by section. It includes deliberate errors, transcripts and example approval IDs. Follow the surrounding instructions in the book before you enter a command.

## Code and history

The accompanying [GitHub repository](https://github.com/airplanecraft/books-edualc-2) contains the chapter checkpoints and the final project. The English edition uses tag `book-v2-ch14.6`, commit `d0de97601b721b68cfa4152a72e5d67bcbef6eee`.

If you prefer Git history offline, use the bundle in place of the code ZIP. From a directory containing the bundle and no existing `edualc-history` folder, run the following.

```sh
git clone -b main books-edualc-2.bundle edualc-history
cd edualc-history
git switch --detach book-v2-ch14.6
git switch -c my-edualc
```

Code is licensed under MIT. Text © 2026 Eric W. All rights reserved.
