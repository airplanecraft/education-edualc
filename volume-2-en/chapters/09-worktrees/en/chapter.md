## 9.1 One task sheet, two ways to read it

On Monday morning, a teammate wants a list of ticket IDs to paste into the shift notes. Someone else needs a board for the planning meeting. She wants to show why some tickets have to wait.

Both teammates would like to try their changes before lunch. If they edit files in the same directory, whose version will the next test run?

Start in ch09/start in the extracted companion. If you came straight to this chapter, run `python lab.py preflight` and choose 9. The small practice session proposes a write with ID W1. Enter `/approve W1` after reading it.

The test has its own ID, T1. Read the request and enter `/approve T1`. If you gave the write approval again, revisit section 1.5 and repeat the check. A test can run code, so it gets a separate decision.

In your terminal run `git --version`. If the command is missing, install Git for Windows on Windows, use `xcode-select --install` on macOS, or install git with your distribution's software manager on Linux. Open a new terminal and check the version again. Return to ch09/start and run these commands.

```bash
python lab.py check-start
python lab.py preview
```

The first command prints your Git version and the practice directory. The preview builds two finished examples. Find the Web ticket ID in the terminal and open the printed board.html file in your browser.

Copy one waiting ticket and the ID of its prerequisite. Cover the page. Could the person reading the shift notes recover both IDs from the terminal list alone?

Write a sentence you could use to accept each teammate's work. The terminal should list the selected project's ready IDs in project order. The board should put those same IDs on the left and each waiting ticket with its prerequisite on the right.

Both views can call the supplied ready(project) function in core.py. The board also needs waiting(project). Keeping the sorting and eligibility rules in core.py means one change to a priority rule can reach both views.

Check your sentences against the data. Open tasks.json in the main directory printed by the preview. Each row contains the ID, status, priority and prerequisite. A final value of null means the ticket has no prerequisite.

Take the Web rows first. Circle every completed ID before deciding where the open tickets go. That way, a completed prerequisite still counts if it happens to appear later in the file.

Web T1 is done. You can use it when checking prerequisites and leave it off both lists. T5 is open and has no prerequisite, so it belongs on the left.

T8 is open and requires T5 to finish. Read the pair aloud as “T8 waits for T5.” Reversing those two IDs would tell the planning meeting to hold up the wrong task. The shift notes need just one line, T5.

Now try API on paper. It has a ticket called T8 too. Put the project name above your answer and predict the terminal line and both board columns. A lookup that used the ID alone could give this ticket another project's prerequisite.

Finally, try Docs. Its name exists in the file and its list contains zero cards. What should the shift lead record for a successful query with nothing ready?

Open a terminal in the cli directory printed by the preview and run both queries.

```bash
python main.py ready API
python main.py ready Docs
```

API should give you T8. For Docs, EMPTY means the query succeeded with zero ready tickets. A misspelling of a project name would give you Unknown project. Move to the preview's board directory and compare the corresponding pages with your predictions.

```bash
python main.py board API
python main.py board Docs
```

Open each newly printed path. Refreshing the Web tab just rereads the old file. Check the project heading before you inspect the columns.

On the API board, T8 stands on its own. On the Docs board, the two headings remain visible even though both lists are empty.

## 9.2 Where did your first commit go?

A **working tree** is a directory of files you can open, edit and test. A commit records a version of the files you selected, and Git gives that commit an ID. A branch is a name that can move forward as you add commits. In Figure 9.1, start with the branch for your current directory.

Git calls your current position HEAD. Draw an arrow from HEAD to that branch, then follow the branch to its commit. What else would you need to identify a directory if two branches lead to the same ID?

```figure id=9.1 src=commits
Follow each branch to its starting commit. Which branches can have the same commit ID?
```

Return to ch09/start and run `python lab.py init-repo`. The lab creates a fresh practice directory with a main directory inside it, sets a practice identity for that repository, and makes the first commit. Keep the start terminal open.

Open a second terminal and type cd, a space and the full main path you just received, in quotes. If you lose the path, run `python lab.py where` in the first terminal.

In main run the following three commands. The first reports files with changes still to commit. The second shows the most recent commit's short ID and message.

The third prints the full ID. Copy that full value to your notes under “starting commit.”

```bash
git status
git log -1 --oneline
git rev-parse HEAD
```

Open README.md in main, add a sentence saying the input comes from project cards, and save it. Run `git diff` to find your sentence. Run `git rev-parse HEAD` again. You can see the edit on disk while HEAD still points to the ID in your notes.

To include the sentence in a commit, select the saved version with `git add README.md`. Git puts the selection in a staging area. Read what you selected with `git diff --cached`. Plain git diff can now be empty because the file on disk matches the staged copy.

Run `git commit -m "Explain inputs"`. Check the latest commit and status again. Put the results in order.

You saved the sentence on disk, staged the file, then made a commit. The branch moved to a new ID at the third step. To see why the middle step matters, try preparing only part of another edit.

Append “Input is a project name.” to README.md, save it and stage the file. Keep your editor open. On the next line add “Output is a list.” and save again. Leave this second edit unstaged.

Draw two boxes. Label them “next commit” and “open in editor.” Which boxes should contain the first sentence? Where should the second one appear?

Run `git status --short`. The two positions before the filename describe different comparisons. The left position compares the staged copy with the current commit.

The right compares the working file with the staged copy. Read `git diff --cached` for the input sentence, then `git diff` for the output sentence. If both sentences are in the staged comparison, you probably staged the file again after your second save.

In this practice directory you can reset the selection and keep the edits. Use the first command below, then check the status and reopen the file. Both sentences remain on disk.

```bash
git restore --staged README.md
git status --short
```

Cut the output sentence into a temporary note. Save README.md, stage it, paste the output sentence back, and save once more. Read both differences and predict what will enter the commit. Run `git commit -m "Describe project input"`, then `git show HEAD:README.md`.

The part before the colon names the version to read. The part after it names the file relative to the repository root. Compare the displayed version with the editor. The saved output sentence can wait for another commit.

Another reader may get a different commit ID for the same sentences. A commit also records its parent, author and time. Compare IDs within your own practice repository.

To start the two teammates at the original baseline, return to start, run `python lab.py init-repo` again and change the second terminal to the newly printed main path. Your README experiment stays in its first practice directory.

## 9.3 Give each teammate a working directory

Your teammates now have a common starting commit. Each wants a directory that can hold work in progress while the other runs a test. A **Git worktree** gives you a checked-out directory with its own working files and staging area.

You can attach several of these directories to one repository. The directories share the repository's commits and branch names. Editing a working file in one leaves the other copies available for their own changes.

Use the new main directory from section 9.2. Check its parent in your file manager. The names cli and board alongside main must be available. Run these commands in main.

```bash
git worktree add -b cli ../cli
git worktree add -b board ../board
git worktree list --porcelain
```

The first command creates a branch named cli at the current commit. It checks that branch out into ../cli. The two dots take you up from main to its parent, so cli and main sit side by side.

The next command does the same for board. Trace those paths from the common parent in Figure 9.2. Putting cli inside main would give you a different layout from the one your tools expect.

```figure id=9.2 src=directories
Follow the three paths to cli_view.py. Which copy changes when you save the file in cli?
```

Read the last command's output in groups separated by blank lines. A line beginning with worktree gives the directory. HEAD gives its checked-out commit. The branch line gives the full branch name, such as refs/heads/cli.

At this point all three IDs should match. Put a directory beside each branch in your notes, then label each terminal with its directory. After switching windows, `git branch --show-current` lets you check the name before editing.

Open cli_view.py from cli, then open cli_view.py from main. Look at the editor's full paths. The files start with the same contents and have different locations on disk. Staging the cli file will select a change only in cli.

You can still read cli's history while standing in main by running `git log cli`. To investigate what the directories share, run `git rev-parse --git-common-dir` in each. Interpret any relative path from the directory in which you ran that command.

Suppose you see only one entry when you list worktrees. The last word of your terminal prompt may say main even if you are inside the earlier README exercise. Run `git rev-parse --show-toplevel` to get the full path.

Compare it with the latest binding reported by `python lab.py where` in start. Return to the matching main and list the trees there. Copy the complete cli and board paths so you can reopen either one later.

You can also check all three branches from the same terminal. Stand in main and run these commands in order.

```bash
git -C ../cli branch --show-current
git -C ../board branch --show-current
git branch --show-current
```

The path after -C sets Git's working directory for that one command. The third command runs in the terminal's own directory again. If you start in ch09/start, the same two dots lead somewhere else.

For your teammate's handoff, record the practice root, branch, file they may edit and starting commit. Leave room for the resulting commit. A short starting ID alone gives your teammate no way to choose between three matching entries.

If the terminal closed between the two add commands, return to the bound main and check the list. Run `git branch --list cli board` too. If cli already has a worktree and board has neither a branch nor a directory, run only the second add command.

An existing branch with no worktree can be checked out using the form in section 9.5. If a destination already contains unfamiliar files, leave it alone and create another practice root from start.

## 9.4 What does a passing title check prove?

In your cli directory open cli_view.py. Change TITLE from Draft to Ready. Keep the supplied imports and change the body of view(project) to `return ready(project)`. Save the file and run these four commands in cli.

```bash
python check.py cli --wiring
python check.py cli
git diff
git status --short
```

The first check asks whether the title has moved beyond Draft. The second compares the returned rows with the expected list for each project. Fix any failure here before staging.

While the change is still unstaged, run `git status --short` in main and board as well. Figure 9.3 shows the result you should see across the three directories. If a different tree lists cli_view.py, check the full path in your editor before you select anything.

```figure id=9.3 src=changes
Which directory still has the edit that needs to enter a commit?
```

Back in cli run `git add cli_view.py`, inspect `git diff --cached`, then run `git commit -m "List ready tasks by project"`. Write the result of `git rev-parse HEAD` on the cli line of your handoff. In board open board_view.py, set TITLE to Board and make the function return `ready(project), waiting(project)`.

The comma packages the two results in a pair. The page takes the first member for its left column and the second for its waiting relationships.

Run `python check.py board --wiring` and `python check.py board` in board. Inspect `git diff`, run `git add board_view.py` and inspect the staged selection. Commit with `git commit -m "Show ready and waiting columns"` and record this tree's HEAD.

Return to main and read its commit ID and both view files. It should still have your baseline and both Draft titles. From there, `git show --stat cli` and `git show --stat board` let you see which file changed in each branch's latest commit.

Now predict the results for a candidate board with a correct title that always returns an empty waiting column. In start run `python lab.py probe coverage`. The lab uses a separate board directory for this deliberately broken candidate. It runs both checks.

Record what each check examined next to its outcome. On paper, design a project with only a waiting ticket among its open tasks. What assertion about the right column would detect the missing pair even when the empty left column was correct?

Your next job is to help the program choose the same file you would choose from the handoff. In ch09/start open trees.py and implement target(main, branch, filename). Write down the two permitted branch and filename pairs. Reject any other pair with ValueError.

From the absolute main path go up to its parent, then down through the named sibling directory to the file. Validate the actual location too. A symbolic link is a filesystem entry that redirects a name to another location. A familiar-looking path can lead somewhere unexpected.

Try your implementation before comparing it with Listing 9.1. The listing uses resolve() to follow the actual path and checks that the expected file already exists.

```listing id=9.1 file=ch09/end/trees.py region=target
```

In start run `python lab.py test all`. The check tries both permitted locations, a filename assigned to the other branch, and inputs that attempt to go up a directory. After it passes, run `python lab.py save-part` to keep your module for assembly.

Saving that module and committing each teammate's view are three separate operations. Keep both commit IDs on the handoff.

Walk through the path calculation using board and board_view.py. If the practice directory is named practice-A, start at practice-A/main, find practice-A, then join board and board_view.py. Look back at Figure 9.2 if you ended up with main/board in the middle. Now change just the branch to cli.

Both trees contain a file named board_view.py. A test for existence alone could therefore select a real file in the wrong tree. The pair check should stop the call before you go looking on disk.

Try the literal filename ../board/board_view.py for cli. The caller has permission to select one specific file. Comparing the original filename preserves the evidence of the attempted detour. Taking only its last component before comparison would throw away information.

Finally, imagine the names match but the file was moved yesterday. Making an empty replacement would leave a view without its imports or function. The job of target ends with returning an existing file or reporting the mismatch. It has no reason to rebuild the directory.

Go back to the separate board path printed by the coverage probe. Read check.py. Its wiring test would even accept a misspelled title as long as it differs from Draft. You can check the required spelling in the file.

The content test walks through the projects and compares the actual result with the expected result. On the failing assertion, read the project first, then compare expected and actual. Cross out the matching left lists. Which pair is missing from the right?

Repair the probe's copy of board_view.py. Add waiting to the imports and replace the fixed empty list with a call to waiting(project). Save and rerun `python check.py board` in this directory. If Python cannot find the name, compare the call with the import.

If Web passes and API fails, check that both calls receive the project parameter. Use `git diff` to inspect what differs from this probe directory's committed version. Return to your handoff for the paths and IDs of the two branches you built yourself.

## 9.5 What stays after you remove a directory?

Return to the original main listed on your handoff. Run `git -C ../cli status --short`. If you see any entries, inspect the files in cli and decide which work belongs in a commit.

When this practice cli is clean, close any terminal still located inside it. Figure 9.4 has two places to look after removal. Cover the last line and predict whether you will still be able to recover the commit ID once the directory is gone.

```figure id=9.4 src=remove
After removing the clean cli worktree, where can you find its saved commit?
```

```bash
git worktree remove ../cli
git worktree list
git branch
git rev-parse cli
```

Compare the final output with your cli handoff entry. The checkout has disappeared from the worktree list. The branch name remains and points to the saved commit. To recover the directory, run `git worktree add ../cli cli` in main.

This time you supply the existing branch as the last argument and leave off -b. Open the recovered cli_view.py. Check the title and run `git -C ../cli log -1 --oneline` from main to identify the commit that supplied the file.

Change one condition. Your teammate says the branch is committed and can be put away, but you find a new shift note in the directory. For this experiment, use the separate completed **preview** directories from section 9.1. Keep the main from your own handoff for the final review.

In the preview cli directory make a file named handoff.txt and write a phrase of your own. Save it and leave it unstaged. Run `git status --short`.

The two question marks before its name mean the file is untracked. Plain `git diff` may be empty. What would a reviewer miss by accepting that empty comparison as proof the directory was clean?

Leave the preview cli directory. From the corresponding preview main, try `git worktree remove ../cli` and read the refusal. Check that cli still appears in `git worktree list` and reopen handoff.txt. Your phrase should still be there.

You can now make an informed choice to preserve it. In preview cli run `git add handoff.txt`, read `git diff --cached`, and run `git commit -m "Save shift handoff"`. Record the new ID, leave that directory, and use the short status command from its main to confirm the worktree is clean.

Remove that clean preview worktree using the same command. From preview main run `git show cli:handoff.txt`. Compare the printed phrase with what you wrote.

Two separate observations support your handoff. The checkout no longer appears in the worktree list, and the saved file remains readable from the branch. If an attempted removal is refused in a different exercise, preserve the directory while you investigate its changes.

Now return to the original main from your handoff, where neither branch includes handoff.txt. Suppose someone edited both views in cli and ran both checks there. Two passing tests could leave the colleague who checks out board with the original draft. To review what each teammate delivered, run these two commands in main.

```bash
git diff --name-only main...cli
git diff --name-only main...board
```

The three dots ask Git to compare the shared starting point with the branch on the right. The option limits the report to filenames. One command should list only cli_view.py and the other only board_view.py. If a report is empty, compare the branch and commit with your handoff, then check its worktree for edits still on disk.

To review the lines themselves, remove --name-only. Pick a function and trace the argument from view(project) to its call into the shared rules. Check your earlier API prediction against the argument it passes.

**Try it with the book closed.** Create a fresh practice root and give the two teammates a worktree each from the same commit. Change just the assigned view in each, run its checks, stage its file and commit. Give a partner the three commit IDs. From main, have them use the branch names to find a changed line in each view.

For a harder handoff, leave an extra uncommitted comment in board. Use the three short status reports to decide which directory can be put away. Keep your saved trees.py for later assembly. The next chapter asks a sidebar to show which directory still holds someone's work.
