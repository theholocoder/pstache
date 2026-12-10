---
name: no-comment
description: "Delete code comments that are not worth keeping, using a fresh subagent, then fix the code those comments were propping up. Works on a diff, the current changes, or given files. Use for /no-comment."
argument-hint: "[paths... | git ref or range]"
disable-model-invocation: true
metadata:
  cost: 1-agent
---

# No comment

A comment in code we control is usually a sign the code failed to say something: a bad name, a missing type, a hidden constraint. This skill deletes those comments and fixes the code where the fix is small. Comments that carry information the code cannot express stay, per the keep-list in `references/comment-reviewer.md`.

## 1. Resolve the scope

Work on what the user asked for:

- **Paths:** every comment in those files, whatever their type.
- **A git ref or range:** comments on lines that diff adds.
- **Nothing:** the current changes, meaning the diff from the merge-base with the base branch to the working tree, staged, unstaged and untracked files included. The base branch is the PR target when one exists, otherwise the default branch (`git symbolic-ref refs/remotes/origin/HEAD`).

For a diff, only comments on added lines are in scope. Pre-existing comments in touched files stay, because touching them mixes unrelated cleanup into the change.

For a diff, keep code, tests, and config and build files (YAML, `.env.dist`, Dockerfile, `compose.yaml`, `.github/workflows/*.yml`, Justfile, and similar). Skip:

- `vendor/`, `node_modules/`, and lock files;
- generated files, such as migrations, `*.g.dart`, and generated API clients;
- Markdown and other docs.

Write down the resolved scope (file list, plus the base ref for a diff) before going on. If it is empty, say so and stop.

## 2. Run the reviewer subagent

Spawn one fresh subagent (`general-purpose` in Claude Code, foreground) whose prompt is the full text of `references/comment-reviewer.md`, followed by the resolved scope. Add nothing about the comments themselves. The point of a fresh subagent is that it has no attachment to comments this session may have written, so your own view of them would defeat it.

The subagent deletes comments and returns a report. It does not change anything else.

## 3. Check its work

Read the report and `git diff` of what it changed. For each problem, correct it yourself:

- **A non-comment change:** revert it.
- **An out-of-scope deletion** (pre-existing line in a diff scope, skipped file): restore it.
- **A deleted keep-list comment:** restore it. Doubt alone is not a reason to restore; the reviewer is told to delete when unsure.
- **A `REVIEW` keep:** try to verify the outside rule it claims (vendor source, official docs). Delete the comment if the claim is false or not about an outside system. Keep it and report it open if you still cannot tell.
- **A flag that names no real problem in today's code:** drop it.

## 4. Fix the flagged code

Each flag names code that needed a comment to be understood, or a suppression hiding a real error. Fix the small ones directly: rename, extract a function or a constant, add a type, delete a dead path, use the right API, remove the cause of a suppressed error. Fix the root cause, not the symptom, and do not add guards to silence an error.

A fix that needs a new design (moving responsibilities, changing a data model, touching code outside the scope) is not small. Report it as open work with a one-paragraph sketch.

Run the project's lint, typecheck and tests on what you changed. A deleted correctness suppression makes them fail until its fix lands, which is expected.

## 5. Offer to encode constraints

The report lists constraint comments it deleted: "do not remove", "keep in sync with X", "call A before B". For each one, propose the cheapest check that enforces it inside the scope: a type, a runtime assertion, a test, or a lint rule. Ask the user, one question per constraint, your pick first and marked (Recommended), with "Leave unenforced" as an option. Write the approved checks. The others go in the report as unenforced.

## 6. Report

Do not commit. Report to the user:

- the scope and the number of comments deleted;
- the TODO/FIXME comments deleted, each with its location and text, so the user can open issues for them;
- the comments kept, grouped by keep-list reason, and any `REVIEW` keeps still open;
- what you restored or reverted from the reviewer's changes, and why;
- the fixes you made, with `file:line`;
- the constraints encoded, and those left unenforced;
- open work: flags too large to fix here, with their sketches.
