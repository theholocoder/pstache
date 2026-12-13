---
name: how
description: "Explain how code works: subsystem architecture, runtime flow, and where things live. Use for \"how does X work\", a code walkthrough before changing something, or placement questions (\"where should this live\", \"which module owns this\", \"is this the right layer\"). Use why for motivation."
metadata:
  cost: 1-agent
---

# How

Answer "how does X work?" with an architectural explanation a senior engineer new to the area can build a working mental model from. Not annotated source code.

If the scope is ambiguous, state your interpretation and go. The user can redirect.

## 1. Explain

For a narrow question (one function, one small module), answer inline.

Otherwise spawn one read-only subagent (`Explore` in Claude Code) with the user's question and this brief:

> Write an architectural explanation for a senior engineer who does not know this area. Explore the codebase until you can explain it so they could start working in it confidently. Use these sections: Overview, Key Concepts, How It Works, Where Things Live (paths), Gotchas. Cite file paths and symbols. You have read-only access.

## 2. Present

Present the explanation. Light edits for clarity or for context from the conversation are fine. Do not substantially rewrite it.
