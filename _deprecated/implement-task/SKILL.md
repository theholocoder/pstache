---
name: implement-task
description: "Implement one task test-first and commit it, without review. Use for /implement-task <issue number or task file>, when the user wants a single task built, or when the pstache Spec playbook runs one per task."
argument-hint: "<issue number | task file path>"
context: fork
agent: pstache:implementer
metadata:
  cost: 1-agent
---

# Implement a task

Implement the task `$ARGUMENTS`. This skill runs in a forked context: it sees its own text and the argument, not the conversation. Everything else comes from the task, its spec, and the repo. If `$ARGUMENTS` names no task, stop and say this skill needs one.

## Start

1. Read `docs/agents/issue-tracker.md` and the task (GitHub: `gh issue view <n> --json title,body,parent,blockedBy,state,assignees`; local: the file). Read its parent spec.
2. If a blocker is still open, stop and report it.
3. Claim the task: GitHub `gh issue edit <n> --add-assignee @me`; local `Status: in-progress`.
4. Record `START=$(git rev-parse HEAD)`.
5. Load the `tdd` skill and follow it. The task's acceptance criteria are the agreed seams.

## Build

- Tick each acceptance criterion as you meet it (`- [ ]` to `- [x]`, in the issue body or the file).
- Run the typecheck and the single test file often.
- Cap fix attempts at 3 per failing test. After 3 distinct attempts, stop on that test, leave it failing or skipped with a TODO naming it, and report it.
- At the end, run the linters and the full test suite.
- If the repo has `verify-*` skills (`.claude/skills/verify-*/SKILL.md`), run each one that covers the feature and report the result. If it has none, say so.
- Follow the repo's contributing rules if it has any.

## Finish with a clean tree

Commit everything so `git status --porcelain` is empty: the repo's commit convention, several commits are fine, only files that belong to this task. Leave unrelated pending changes alone and mention them. Never push. Never amend, rebase, or reset commits you didn't make in this run.

Never mark the task done: no `Status: done`, no closing the issue. Done comes after review, from the pstache Spec playbook or the PR that closes it.

Never review your own work and never spawn a reviewer.

## Answer

1. `git log --oneline $START..HEAD` and the results of the final lint and test runs.
2. This line, verbatim: "Not reviewed yet: run `/code-review <START>..HEAD` before marking this done.", with `<START>` replaced by the sha.
