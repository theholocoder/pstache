---
name: restate
description: "Re-pitch the last message plainly, or restate the user's goal. Use for /restate (last message) or /restate goal."
argument-hint: "[goal]"
disable-model-invocation: true
metadata:
  cost: inline
---

Mode: $ARGUMENTS

- No argument: your last message did not land. Re-pitch it: give a little context, drop the jargon, say it simply and briefly, like one person talking to another. Use Simplified Technical English.
- `goal`: restate in your own words what you think my goals are and what problem I am trying to solve. Plain English.

In both modes, use the project glossary's vocabulary if one exists (path in `docs/agents/domain.md`, or `GLOSSARY.md`).
