# Spec

**You orchestrate. Implementers write the code, a fresh reviewer reviews it, and you never do either.** This playbook runs a spec that already has tasks: GitHub sub-issues, or files in `.scratch/<feature>/tasks/`. A spec without tasks goes through `tasks` first.

1. **Load the work.** Read `docs/agents/issue-tracker.md`, the spec, and the list of its tasks (GitHub: `gh issue view <spec> --json number,title,body,subIssues`; local: `.scratch/<feature>/tasks/`). List the tasks; don't read their bodies, each implementer does.
2. **Implement each ready task, one at a time**, because tasks share the working tree. While a task is still to do:
   1. Pick a ready task: every blocker done (closed on GitHub, `Status: done` locally). If none is ready but some remain, stop and report the cycle or the external blocker.
   2. Record `TASK_BASE=$(git rev-parse HEAD)`.
   3. Spawn one `pstache:implementer` subagent with the task id and this brief:
      - Read `docs/agents/issue-tracker.md`, the task (GitHub: `gh issue view <n> --json title,body,parent,blockedBy,state,assignees`; local: the file), and its parent spec. If a blocker is still open, stop and report it.
      - Assign the task: GitHub `gh issue edit <n> --add-assignee @me`; local `Status: in-progress`.
      - Follow `tdd`, with the task's acceptance criteria as its seams. Tick each criterion as it holds (`- [ ]` to `- [x]`, in the issue body or the file).
      - At most 3 attempts per failing test. After the third, leave it failing or skipped with a TODO naming it, and report it.
      - At the end, run the linters and the full test suite.
      - Commit so `git status --porcelain` is empty, only files that belong to the task. Never push. Never mark the task done. Never review your own work.
      - Report `git log --oneline` of your commits, the lint and test results, and any test left with a TODO.
   4. Check `git status --porcelain`. Commit leftovers that belong to the task (`chore(wip): leftovers from <task>`). If they look unrelated, stop and report them.
   5. If `git log --oneline $TASK_BASE..HEAD` is empty, report that the task produced nothing.
3. Run [Verify](verify.md). Give each failure, with its output, to one `pstache:implementer` subagent that commits the fix.
4. Run [Review](review.md). The spec is the spec issue or file. Each round, give the must-fixes verbatim to one `pstache:implementer` subagent that commits the fixes.
5. **Mark done**, after a clean review only. Local: set `Status: done` in each task file and commit. GitHub: leave the task issues open; the PR closes them with one `Closes #<n>` line per task.
6. Run **Opening a PR**.

**Reply:** the PR URL, the tasks done, the verdict of the last review round and the round count, the declined list, the open questions with your pick, and the screenshot paths to drag into the PR.
