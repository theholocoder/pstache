---
name: implement
description: "Take a GitHub issue, a spec, or a request to an open, reviewed PR: build it test-first, review it in up to 3 fresh reviewer rounds, push, and open the PR. Use for /implement <issue | spec | text>."
argument-hint: "<issue number | issue URL | spec | free text>"
disable-model-invocation: true
metadata:
  cost: n-agents
---

# Implement

Implement `$ARGUMENTS` and open a reviewed PR for it.

Typing `/implement` is the user's go-ahead to commit, push the branch, and open a ready PR. Run unattended. Stop and ask the user only in these four cases, each time with the option you would pick:

- the tree is dirty at the start (step 2);
- the issue is too big (step 1);
- a must-fix comes back after two fixes;
- two requirements clash.

Every other question goes into the PR body and the final report.

Review always runs in a fresh reviewer subagent through the `code-review` skill. The session or agent that wrote the code never reviews it.

## 1. Load and classify

Read `docs/agents/issue-tracker.md` if the repo has one. Then load the work:

- **Issue number or URL**: `gh issue view <n> --json number,title,body,comments,labels,subIssues`.
- **Local spec path**: the spec file and its tasks in `.scratch/<feature>/tasks/`. List the tasks; don't read their bodies.
- **Free text**: the text is the request.

Name the **type**, which sets the branch prefix and the build path:

| Type | When | Prefix |
|---|---|---|
| Bug | something is broken, throws, fails, or regressed | `fix` |
| Feature | new behavior | `feat` |
| Refactor | the structure changes, the behavior doesn't | `refactor` |

Pick the **mode**:

- **Spec mode**: the argument is a local spec path, or the issue has sub-issues.
- **Too big**: the request spans several subsystems, needs several PRs to land safely, or leaves open design questions that a `prototype` can't settle. Write nothing. Tell the user which of these holds, citing the issue, and suggest `/grill`, then `/spec`, then `/tasks`, then `/implement <spec>`. Stop.
- **Direct mode**: everything else.

## 2. Prepare

1. Run `git status --porcelain`. If it lists changes, stop and ask the user what to do with them.
2. If the session is on the default branch, create `<prefix>/<n>-<slug>`: `n` is the issue number, `slug` a few words of its title in kebab case. Free text has no number: `<prefix>/<slug>`. On any other branch, stay there.
3. Record `BASE=$(git rev-parse HEAD)`.
4. Load the `engineering-principles` skill.
5. Write down, before any code:
   - the goal, in one sentence;
   - the smallest change that meets it;
   - the data shape the change touches, and its structure;
   - in direct mode, the **acceptance criteria**: a checklist with one observable behavior per line, taken from the issue body, its comments, and its repro steps. Review checks the change against this list. In spec mode, the tasks carry the criteria.

## 3. Build

### Direct mode

You write the code in this session. Load the `tdd` skill and follow it, with the acceptance criteria as its seams.

- **Bug**: follow the evidence rules of [the bug-fix playbook](../pstache/references/bug-fix.md) and find the cause with the `diagnose` skill. Write a test that fails on the bug and commit it before the fix, so history shows red, then green.
- **Feature**: when the change crosses a function boundary, place the seams with `codebase-design` before the first test.
- **Refactor**: pin the current behavior and move in small green steps, as in [the refactoring playbook](../pstache/references/refactoring.md).

Commit in small commits with the repo's convention, Conventional Commits when it has none. Tick each criterion as it holds.

### Spec mode

You orchestrate. Implementers write the code, one task at a time, because tasks share the working tree. While a task is still to do:

1. Pick a ready task: every blocker done (closed on GitHub, `Status: done` locally). If none is ready but some remain, stop and report the cycle or the external blocker.
2. Record `TASK_BASE=$(git rev-parse HEAD)`.
3. Run the `implement-task` skill with the task id. It forks into an `implementer` subagent and returns its commits.
4. Check `git status --porcelain`. Commit leftovers that belong to the task (`chore(wip): leftovers from <task>`). If they look unrelated, stop and report them.
5. If `git log --oneline $TASK_BASE..HEAD` is empty, report that the task produced nothing.

## 4. Verify

Run the linters, the typecheck, the full test suite, and each `verify-*` skill (`.claude/skills/verify-*/SKILL.md`) that covers the change. If none covers it, say so.

Then run the change for real: a browser run for UI, the command for a CLI, a request for an API. For a bug, the original repro passes in the place where it failed.

Fix every failure before review. In direct mode, fix it yourself. In spec mode, spawn one `pstache:implementer` subagent with the failing output and have it commit the fix.

## 5. Review

Read [the review-loop skill](../review-loop/SKILL.md) as a file and follow it, unattended. Claude Code refuses to load a `disable-model-invocation` skill through the Skill tool from inside another skill, so read the file directly.

- The fixed point is `BASE`. The spec is the issue or the spec file. Add the acceptance criteria to the brief, or the request text and the criteria for free text.
- Run at most 3 rounds, one after another. Each round runs `code-review` in a fresh reviewer subagent.
- In direct mode, fix the must-fixes yourself. In spec mode, give them verbatim to one `pstache:implementer` subagent per round.
- Keep the open questions, each with your pick, and the declined list for the PR body.

If round 3 is still not clean, go on to step 6. List the open findings, and the last fixes no reviewer saw, at the top of the PR body.

In spec mode, after a clean round, set `Status: done` in each local task file and commit. GitHub issues stay open: the PR closes them.

## 6. Open the PR

1. Load the `pr` skill. Write the title and body from the issue or spec, `git log $BASE..HEAD`, `git diff --stat $BASE..HEAD`, and the last review report. Save the body in a directory from `mktemp -d`.
2. Add one `Closes #<n>` line per issue the PR completes: the issue in direct mode, each task issue in spec mode. Free text closes nothing.
3. Add a `## Review` section: the verdict and round count, the declined list with its quotes, and the open questions, each with your pick.
4. Screenshots go in as placeholders, as the `pr` skill describes. Keep their local file paths for the report.
5. Run `git push -u origin HEAD`, then `gh pr create --title "..." --body-file <file>`, ready for review.
6. Read the PR back with `gh pr view --json url,title,isDraft,state` and check that it matches what you sent.

## Report

- The PR URL.
- The verdict of the last round and the number of rounds.
- The open questions, each with your pick, marked recommended.
- The screenshot file paths to drag into the PR, if any.
- The principles applied: each principle that changed a decision, and the choice it changed.
