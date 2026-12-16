---
name: tasks
description: "Break a spec, plan, or the current conversation into tracer-bullet tasks with blocking edges, and publish them to the repo's issue tracker. Use for /tasks, \"split this into tasks\", \"break this down\", or after the spec skill."
metadata:
  cost: inline
---

# Tasks

Break the work into **tasks**: tracer-bullet vertical slices, each declaring the tasks that **block** it.

Read `docs/agents/issue-tracker.md`. If it doesn't exist, ask the user whether to run `/setup` first or to write local files under `.scratch/<feature>/tasks/`.

## 1. Gather context

Work from the conversation. If the user passes a spec (an issue number, a URL, a path), read its full body and comments.

## 2. Explore

Read the code you haven't read yet. Use the glossary's terms in titles and bodies, and respect the ADRs in the area. Look for a prefactor that makes the change easy: "make the change easy, then make the easy change".

## 3. Draft vertical slices

- Each task cuts a narrow but complete path through every layer (schema, API, UI, tests), not one layer.
- A finished task is demoable or verifiable on its own.
- Each task fits in one fresh context window.
- Prefactoring comes first.

Give each task its blocking edges: the tasks that must finish before it can start. A task with no blocker starts immediately.

**Wide refactors are the exception.** One mechanical change whose blast radius spans the codebase (rename a column, retype a shared symbol) can't land green as a slice. Sequence it expand-contract: add the new form beside the old; migrate callers in batches (per package or folder), each batch a task blocked by the expand; then delete the old form in a task blocked by every batch.

## 4. Check with the user

Show a numbered list. For each task: title, blocked by, and what it delivers end to end. Ask:

- Is the granularity right, too coarse or too fine?
- Does each edge reflect a real dependency?
- Should any task be merged or split?

Iterate until the user approves.

## 5. Publish

Publish in dependency order, blockers first, so each edge can point at a real identifier. Use [assets/task-template.md](assets/task-template.md) for each body.

- **GitHub**: one issue per task, labelled `task`, attached to the spec as a sub-issue, with native "blocked by" edges (commands in the tracker file).
- **Local**: one file per task, `.scratch/<feature>/tasks/<NN>-<slug>.md`, numbered from `01`, with `Status: todo` and a `Blocked by:` line.

Never close or edit the spec itself.

No file paths or code snippets in a task: they go stale. Exception: a snippet from a prototype that states a decision more precisely than prose. Trim it to the decision and say it came from a prototype.

## Next

Ready tasks are those whose blockers are all done. Offer `/pstache <spec>` for the whole spec, or `/pstache <task#>` for one task.
