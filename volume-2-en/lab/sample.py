"""Build the English sales preview with the full table of contents."""
from pathlib import Path
import tempfile,sys,json,subprocess,shutil
b=Path(__file__).resolve().parents[1]
picks={'04-memory':'Try the first two demos in ch04/end. Switch to ch04/start to implement the functions.',
       '11-workers':'Run the first pair in ch11/end. Write your own dispatcher in ch11/start.',
       '12-evals':'Use the completed branches supplied by the lab in ch12/start. You can try the demo in ch12/end first.'}
with tempfile.TemporaryDirectory(dir=b.parent) as temp:
    draft=Path(temp)
    shutil.copytree(b/'chapters',draft/'chapters')
    shutil.copytree(b/'front',draft/'front')
    for name in ('code','cover.png','glossary.yaml','book.yaml'):
        (draft/name).symlink_to((b/name).resolve())
    front=draft/'front/en'
    rows=['## Inside Volume II','', '| Chapter | Full contents | Included |','|---|---|---|']
    for n,key in enumerate(json.loads((b/'book.yaml').read_text())['chapters'],1):
        path=draft/'chapters'/key/'chapter.yaml'
        data=json.loads(path.read_text())
        if key in picks:
            data['requiresNote']=picks[key]
            path.write_text(json.dumps(data,ensure_ascii=False))
        rows.append(f'|{n}|{data["title"]["en"]}|{"Yes" if key in picks else ""}|')
    rows+=['','The full book also includes answers to the self-checks and a glossary. This preview includes the entries for the three chapters above.']
    (front/'preface.md').write_text('\n'.join(rows)+'\n')
    (front/'how-to-use.md').write_text("""## Two answers on Monday morning

Your colleague asked for the API team's list. Both branches passed their tests. Look at the two answers before you read the code.

| Project requested | Ready in the terminal | Ready on the board | Waiting on the board |
|---|---|---|---|
| API | T8 and T9 | T5 | T8 waits for T5 |

Which project did the board actually open? Web has a ticket called T8 too. It needs a report from T5. The API team's T8 can start immediately.

Jump to Chapter 12 to trace the missing argument. To see how two assistants made the changes, start with Chapter 11. For a shorter first experiment, try Chapter 4. You'll get a team preference into a new conversation and keep it out of another team's work.

## Open a lab

Edualc is the coding assistant you'll build. TaskFlow is the task tracker it edits. Download the [English companion](https://github.com/airplanecraft/books-edualc-2/tree/book-v2-ch14.6) and unpack the entire ZIP. Keep the folder with README.md and all fourteen chapter directories together. You can try the three labs without a model account or saved modules from earlier chapters.

Use Python 3.12. Chapters 11 and 12 also use Git. Run these commands in your system terminal to check your tools.

```sh
python --version
git --version
```

Each chapter tells you when to use its working example in `end` and when to edit your copy in `start`. Check the directory before running a command. The labs print a fresh path when they create a project. Save that path alongside your results.

## Read a pair of results

A ready list holds the IDs you can start now. A waiting list pairs each blocked ticket with the one it needs. Smaller priority numbers come first. Ties keep their input order. An empty list can be correct for a project with no work.

Enter slash commands at the assistant prompt. Review the proposed edit and use the approval ID on your own screen. Once the file has changed, ask for a test separately. After a restart, compare the actual file with the old and proposed versions before deciding which step to repeat.

For Chapter 11, keep a terminal at the Edualc prompt for assigning tasks. Open a second terminal in the printed working directory to inspect the files with Git. If you lose track of a path, return to the first window before running another command.

The recorded experiments in Chapter 12 replay offline. You can examine a failed proposal and compare the elapsed times without paying for new requests. In the full book you'll install your own assistant and hand the two views to another team for a fresh test.
""")
    for ext in sys.argv[1:] or ['pdf','epub']:
        subprocess.run(['node',b.parents[1]/'tools/src/cli.ts','build',draft,'--lang','en','--sample',','.join(picks),'--format',ext,'--out',b/'delivery'/f'edualc-volume-2-en-preview.{ext}'],check=True)
