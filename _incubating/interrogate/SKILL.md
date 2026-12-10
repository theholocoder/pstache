---
name: interrogate
description: "Adversarial review: subagents try to break a change or design, and only findings proven by a run survive. Use for /interrogate [count] [scope]."
argument-hint: "[count] [scope]"
disable-model-invocation: true
metadata:
  cost: n-agents
---

# Interrogate

Adversaries try to break a change or a design. A finding survives only when a run proves it. Report the findings; do not apply fixes.

Arguments: `$ARGUMENTS`. A leading number is the adversary count (default 2). The rest is the scope.

## Frame

The scope is what the user names; otherwise the branch diff from its merge base with the base branch, through the working tree. State the intent in two or three sentences, from the user's message, the commits, and the PR description. Ask the user when the intent is unclear.

## Fan out

Commit or copy uncommitted changes so each adversary sees them. Spawn the adversaries in parallel, each in its own git worktree (`isolation: worktree` in Claude Code), on the session model. Give each the scope, the intent, a different angle (for example: inputs and edge cases; concurrency, ordering and failure paths; data and contracts across boundaries), and this brief:

> Break this change. Prove each finding with a run against the real code: a failing test, a repro script, or command output that shows the wrong behavior. For a design or plan, run a prototype or probe the current tree. Keep repros in your own worktree. Report each finding with a title, the exact command, the output it printed, and the output the intent requires. Leave out anything you did not run: style, naming, structure, and risks that need a future change to matter. No findings is a valid result.

## Verify

Rerun each finding's command yourself. Keep it when the output shows the failure and the failure breaks the intent. Drop the rest. Merge findings that share a root cause. Keep every verified finding, whichever adversary found it.

## Output

- **Intent**: the restatement.
- **Findings**: for each verified finding, the command, its output, how it breaks the intent, and which adversaries found it. Say "no verified findings" when none survive.
- **Dropped**: per adversary, the count of dropped findings and why.
