If you can read a Python function, follow a dictionary lookup and tell why a test failed, you're ready. Bring a text editor and a terminal. You can finish the project without a model account.

## Find your starting files

Download the [English companion](https://github.com/airplanecraft/books-edualc-2/tree/book-v2-ch14.6) and choose **Code → Download ZIP**, or use the supplied `books-edualc-2.zip`. Unpack the archive into a folder where you can edit files. Open the folder that contains `README.md` and `ch01`. We'll call this the project root. Keep the original ZIP somewhere else so you can start a fresh exercise without replacing your work.

Open `ch01`. You'll see two copies of the exercise. Work in `start`. Save `end` for the moment when you want to compare your solution with mine. Section 1.2 walks you through checking Python and running your first command.

A command beginning with `python` goes in your system terminal. A command like `/status` goes to Edualc while it's running. If your shell says it can't find `/status`, check which prompt you're looking at before you reinstall anything.

We used Python 3.12.12 for this edition. If you have several versions installed, use the interpreter you checked in Chapter 1 wherever you see `python`. The copyright page lists the companion repository and the version used for the examples. Match that version when comparing your results.

If you use Git, you can get the same files from your system terminal. Choose a parent directory where you want to keep your work.

```sh
git clone https://github.com/airplanecraft/books-edualc-2.git
cd books-edualc-2
git switch --detach book-v2-ch14.6
```

Git calls this a detached checkout. To keep your own commits on a branch, run `git switch -c my-edualc` here. You can follow the exercises using just the extracted ZIP.

## Decide what to run

In Chapter 1 a script supplies the assistant's suggestions, much as a play gives an actor the next line. Your computer still reads files, edits a practice copy and runs tests. Try refusing a change and opening the file yourself.

Later you'll see three labels that tell you where a suggestion came from.

| Mode | What you can learn from a run |
|---|---|
| `script` | You know what the assistant will propose. You can test what your code does with that proposal. |
| `replay` | You can inspect a recorded response and try a different way to handle it. |
| `live` | A model receives a new request. Its answer may differ from the recording. A provider may charge for the call. |

The required route uses scripts and recordings. Replaying the local model runs in Chapter 12 makes no new model requests. The final project tests the assistant you assemble. We haven't measured how often a live model can complete that project on its own.

Use practice files you trust. A local process runs with your account's permissions. Only load code, saved parts and plugins whose origin you know. Keep credentials out of your practice files.

## Choose a route

If you're new to coding assistants, follow Chapters 1 and 2 in order. You'll see a single request through to a tested change, then decide which settings should carry over to the next run.

If you already build tools, try a question first. What should the assistant remember about a project? Start at Chapter 4. Where can two assistants edit files without overwriting each other's work? Start at Chapter 9. Chapters 11 and 12 also have their own starting files.

| Chapters | What to have ready |
|---|---|
| 1–6 | Python 3.12 and its standard library |
| 7–8 | A separate Python environment for MCP. The first install may need internet access. |
| 9–12 | Git and a terminal. Keep the path to the Python environment from Chapter 7. |
| 13 | Your saved parts from Chapters 1–12 and the environment for the local service |
| 14 | The package you installed and checked in Chapter 13 |

On Windows, I recommend working in WSL from the beginning. The terminal display in Chapter 10 uses `curses`. Check that Python, Git and your project files are all available in the same Linux environment.

## Keep your build

After you test each part, follow the chapter's save instructions. Keep the whole project folder, especially the new `my-build` directory. If you skip ahead for an experiment, come back for the missing parts before Chapter 13. That's when you'll assemble the assistant you'll use for the handoff.
