# Edualc 英文上册 · 定稿目录

[两册设计](../SERIES.md) · [产品边界](../PRD.md) · [完整教学规划](../taskflow/outline.md) · [章节交接](../ROADMAP.md)

## [1. How does a coding agent work, and why start with DeepSeek?](chapters/01-first/en/chapter.md)

- 1.1 Why is yesterday's closed task back on today's list?
- 1.2 Search for login on your computer
- 1.3 Ask the agent to find the line that chooses the IDs
- 1.4 Why can a matching keyword still produce the wrong list?

## [2. Connect to DeepSeek and ask a follow-up question](chapters/02-chat/en/chapter.md)

- 2.1 Why does a search find a finished task?
- 2.2 Put the follow-up after the answer
- 2.3 Send one question and read the reply
- 2.4 Carry the first reply into a second request
- 2.5 Can the model name a file on your computer?

## [3. Use function calling to request a file](chapters/03-tools/en/chapter.md)

- 3.1 Read a file by a fixed name
- 3.2 Tell the model which tool it can request
- 3.3 Validate a request and return a result with its ID
- 3.4 Review and quick reference

## [4. Build an agent loop that answers from a file](chapters/04-loop/en/chapter.md)

- 4.1 Send the receipt back
- 4.2 Count one turn per request
- 4.3 Decide when to stop
- 4.4 Ask a question only this file can answer

## [5. Inspect a call, pause it and switch models](chapters/05-cli/en/chapter.md)

- 5.1 Which call opened the file?
- 5.2 Ask another question in the same terminal
- 5.3 Stop before the second read
- 5.4 Where will the next request go?

## [6. Find the line TaskFlow runs](chapters/06-search/en/chapter.md)

- 6.1 Which search received your question?
- 6.2 Give each hit an address
- 6.3 Pass the reason for your choice to the next step

## [7. Who decides whether Edualc can change a file?](chapters/07-policy/en/chapter.md)

- 7.1 Write down exactly what would change
- 7.2 Count calls where the work happens
- 7.3 Keep approval within the current call

## [8. Review, apply and undo an edit](chapters/08-edit/en/chapter.md)

- 8.1 Find the line to change with three task cards
- 8.2 Turn a proposed edit into a readable comparison
- 8.3 Why read the file again at approval?
- 8.4 Rearrange the cards to test a lucky answer

## [9. The assistant says it’s fixed. How can you tell?](chapters/09-tests/en/chapter.md)

- 9.1 Write down the IDs you expect back
- 9.2 Why approve the test run separately?
- 9.3 Send a failure back to the assistant

## [10. Write project rules in EDUALC.md](chapters/10-rules/en/chapter.md)

- 10.1 Did the earlier instruction reach the next request?
- 10.2 Where does a fresh conversation find the project preference?
- 10.3 Can a project file skip approval?

## [11. What did the model see?](chapters/11-context/en/chapter.md)

- 11.1 Find the evidence behind an answer
- 11.2 Decide what gets the remaining space
- 11.3 Replace a long log with one verifiable line
- Troubleshooting
- Summary

## [12. Switch from DeepSeek to another provider](chapters/12-adapters/en/chapter.md)

- 12.1 Does changing the request format mean reading the file twice?
- 12.2 Where does the other provider put the same tool result?
- 12.3 Choose the destination before looking up the credential

## [13. Install Edualc in a clean Python environment](chapters/13-install/en/chapter.md)

- 13.1 How a command finds the assistant
- 13.2 Install the deliverable in a second environment
- 13.3 Take a report assignment outside the source tree

## [14. Final project: build the Today list for TaskFlow](chapters/14-project/en/chapter.md)

- 14.1 A ticket without instructions
- 14.2 Give the installed assistant the ticket
- 14.3 Which failure belongs in the handoff?
- 14.4 Hand the program to tomorrow's shift
