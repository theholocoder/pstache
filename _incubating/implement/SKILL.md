---
name: implement
description: "Implement a whole spec end to end: run implement-task for each ready task, verify, get an independent code review with up to 3 fix rounds, then draft the PR. Use for /implement <spec issue or path>."
argument-hint: "<spec issue number | spec path>"
disable-model-invocation: true
metadata:
  cost: n-agents
---

# Implement a spec

Implement the spec `$ARGUMENTS` and its tasks.

You orchestrate. Every implementer and reviewer runs in its own subagent. You never write or review code yourself, and the agent that wrote code never reviews it.

## 1. Load the work

Read `docs/agents/issue-tracker.md`, the spec, and the list of its tasks (GitHub: `gh issue view <spec> --json subIssues`; local: `.scratch/<feature>/tasks/`). List the tasks; don't read their bodies, each implementer does.

## 2. Start clean

Check `git status --porcelain`. If the tree is dirty, stop and ask the user what to do with the changes. Record `BASE=$(git rev-parse HEAD)`.

## 3. Implement each ready task, one at a time

While a task is still to do:

1. Pick a ready task: every blocker done (closed on GitHub, `Status: done` locally). If none is ready but some remain, stop and report the cycle or the external blocker.
2. Record `TASK_BASE=$(git rev-parse HEAD)`.
3. Run the `implement-task` skill with the task id. It forks into an `implementer` subagent and returns its commits.
4. Check `git status --porcelain`. Commit leftovers that belong to the task (`chore(wip): leftovers from <task>`); stop and report if they look unrelated.
5. If `git log --oneline $TASK_BASE..HEAD` is empty, report that the task produced nothing.

Tasks run one at a time because they share the working tree.

## 4. Verify

Run the repo's linters and full test suite, and each `verify-*` skill that covers the spec (say so if there is none). On failure, spawn one `pstache:implementer` subagent with the failing output and have it commit a fix.

## 5. Review, at most 3 rounds

Run the `code-review` skill on `$BASE..HEAD` with the spec reference. It forks into a fresh `reviewer` subagent.

On `REQUEST_CHANGES` or `INCOMPLETE`: spawn one `pstache:implementer` subagent with the blocking findings, verbatim, and have it commit the fixes. Then run `code-review` again on `<previously reviewed HEAD>..HEAD`, passing the spec and the open findings from the last report. After 3 rounds without approval, stop and hand the open findings to the user.

## 6. Mark done

After `APPROVE` or `APPROVE_WITH_RESERVATIONS` only:

- Local: set `Status: done` in each task file and commit.
- GitHub: leave the issues open. The PR closes them with one `Closes #<n>` line per task.

## 7. Draft the PR

Load the `pr` skill and write the title and body from the spec, `git log $BASE..HEAD`, `git diff --stat $BASE..HEAD`, and the final review. Never push and never open the PR: show the text and ask.

## Report

Tasks done, review verdict and round count, `git log --oneline $BASE..HEAD`, and the PR title and body.
