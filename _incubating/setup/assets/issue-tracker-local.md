# Issue tracker: local markdown

Specs and tasks for this repo live as markdown files in `.scratch/`.

## Specs and tasks

- **Spec**: `.scratch/<feature>/spec.md`.
- **Task**: one file per task, `.scratch/<feature>/tasks/<NN>-<slug>.md`, numbered from `01`. Never one combined file.
- **Blocking edge**: a `Blocked by: 01, 03` line near the top of the task file.
- **Task states**: a `Status:` line near the top, one of `todo`, `in-progress`, `done`. A task is ready when it is `todo` and every task it lists is `done`.
- **Comments**: append under a `## Comments` heading at the bottom of the file.

## Commands

- **Create**: write the file, creating the folder if needed.
- **Read**: read the file. The user usually passes the path or the task number.
- **Claim**: set `Status: in-progress` and save before any work.
