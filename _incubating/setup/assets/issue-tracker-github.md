# Issue tracker: GitHub

Specs and tasks for this repo live as GitHub issues. Use the `gh` CLI (2.106 or later for the sub-issue and blocking flags). `gh` infers the repo from `git remote -v` inside a clone.

## Specs and tasks

- **Spec**: one issue labelled `spec`, titled `Spec: <feature>`.
- **Task**: one issue labelled `task`, attached to its spec as a sub-issue.
- **Blocking edge**: a native "blocked by" relationship on the task.
- **Task states**: open and unassigned is to do; assigned is in progress; closed is done. The PR that implements a task closes it with `Closes #<n>`.

## Commands

- **Create a spec**: `gh issue create --title "Spec: ..." --label spec --body-file <file>`.
- **Create a task**: `gh issue create --title "..." --label task --parent <spec> --blocked-by <n>,<n> --body-file <file>`.
- **Add an edge later**: `gh issue edit <task> --add-blocked-by <n>`.
- **Read**: `gh issue view <n> --json number,title,body,labels,state,assignees,blockedBy,parent,comments`.
- **List a spec's tasks**: `gh issue view <spec> --json subIssues`.
- **Ready tasks**: open, unassigned, and every issue in `blockedBy` closed.
- **Claim**: `gh issue edit <n> --add-assignee @me`.
- **Comment**: `gh issue comment <n> --body "..."`.

GitHub shares one number space for issues and PRs. Resolve a bare `#42` with `gh issue view 42`, then `gh pr view 42`.
