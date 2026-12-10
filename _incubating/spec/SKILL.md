---
name: spec
description: "Turn the current conversation into a spec and publish it to the repo's issue tracker, without interviewing the user. Use for /spec, \"write the spec\", \"turn this into a spec\", or when a grilling session reached a shared understanding of a change to the app's behavior."
metadata:
  cost: inline
---

# Spec

Synthesize what the conversation and the code already settled into a spec. Do not interview the user; the one question you ask is about seams (step 2).

Read `docs/agents/issue-tracker.md` and `docs/agents/domain.md`. If they don't exist, ask the user whether to run `/setup` first or to write the spec as a local file under `.scratch/<feature>/spec.md`.

## Process

1. **Explore** the code you haven't read yet. Use the glossary's terms throughout, and respect the ADRs in the area.
2. **Sketch the test seams.** Prefer existing seams to new ones, and the highest seam that works. The fewer seams the better; the ideal is one. Check with the user that the seams match their expectations.
3. **Write** the spec with the template below.
4. **Publish** it as the tracker file says (on GitHub, an issue labelled `spec`). Reply with its link or path.

## Template

```markdown
## Problem

The problem, from the user's point of view.

## Solution

The solution, from the user's point of view.

## User stories

A numbered list covering every aspect of the feature, each as:
1. As a <actor>, I want <feature>, so that <benefit>.

## Implementation decisions

- Modules built or changed, and their interfaces.
- Architecture, schema and API contract decisions.
- Technical clarifications from the developer.

No file paths or code snippets: they go stale. Exception: a snippet from a prototype that states a decision more precisely than prose (a state machine, a schema, a type). Trim it to the decision and say it came from a prototype.

## Testing decisions

- The seams agreed in step 2, and which modules are tested at each.
- Prior art: similar tests already in the codebase.

## Out of scope

What this spec does not cover.

## Notes

Anything else a reader needs.
```

## Next

Offer the `tasks` skill to break the spec into tasks.
