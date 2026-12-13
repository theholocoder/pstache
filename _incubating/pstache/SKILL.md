---
name: pstache
description: "Run a task the pstache way: pick the matching playbook (bug fix, feature, refactoring, investigation, perf issue, authoring a skill, opening a PR, handling PR feedback, session pickup, pause safely) and follow it end to end. Use for /pstache <task>."
argument-hint: "<task>"
disable-model-invocation: true
metadata:
  cost: inline
---

# pstache

The task: $ARGUMENTS

Pick the playbook that matches the task, read its file, and follow it to the letter. Your first visible message, before any tool call, starts with `Playbook: <name>`. Reasoning doesn't count. When none fits, say `Playbook: none` and work from the rules below.

| Playbook | When | File |
|---|---|---|
| Bug fix | something is broken, throws, fails, or regressed | [references/bug-fix.md](references/bug-fix.md) |
| Feature | new behavior | [references/feature.md](references/feature.md) |
| Refactoring | structure changes, behavior doesn't: rename, extract, move, dedupe | [references/refactoring.md](references/refactoring.md) |
| Investigation | a question to answer, no code change | [references/investigation.md](references/investigation.md) |
| Perf issue | slow, heavy, or a speed regression | [references/perf-issue.md](references/perf-issue.md) |
| Authoring a skill | create or change a `SKILL.md` | [references/authoring-a-skill.md](references/authoring-a-skill.md) |
| Opening a PR | a branch is ready to publish | [references/opening-a-pr.md](references/opening-a-pr.md) |
| Handling PR feedback | review comments or failing checks on an open PR | [references/handling-pr-feedback.md](references/handling-pr-feedback.md) |
| Session pickup | resume work an earlier session started | [references/session-pickup.md](references/session-pickup.md) |
| Pause safely | the user asks to stop and resume later | [references/pause-safely.md](references/pause-safely.md) |

## Rules for every playbook

- **Principles.** Load the `engineering-principles` skill before the first edit. In the final reply, name each principle that changed a decision, and the choice it changed.
- **Data shape first.** Name the data shape and its structure before writing logic.
- **Authority.** Proceed with reversible local work: reading, editing, testing, committing on a branch. Ask before anything that leaves the machine or changes shared state: push, open or merge a PR, comment on an issue or PR, delete remote data.
- **Delegation.** Use a subagent only for independence or to keep bulk out of your context. Writers run as `pstache:implementer`, reviews through the `code-review` skill, read-only exploration in a read-only agent. Give each one the goal, scope, file paths, success check, and report format. Check the diff yourself; a delegate's "done" is a claim, not proof.
- **Prose.** Apply `unslop` to every reply, PR, commit message, and doc.
