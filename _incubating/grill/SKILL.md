---
name: grill
description: "Grill the user about a planned change and write the glossary and ADRs as decisions settle. Use when the user wants to design or plan a feature or change with docs, says \"grill me\" about a change to the app, or before the spec skill."
metadata:
  cost: inline
---

# Grill

Load the **grilling** and **domain-modeling** skills, then run the grilling session and apply domain-modeling throughout it: challenge terms against the glossary, sharpen fuzzy words, and write each resolved term and each hard-to-reverse decision the moment it settles.

When the frontier is empty and the user confirms the shared understanding, offer the next step:

- A change to the app's behavior: offer the **spec** skill.
- A small change with no spec needed: offer to start, through `/pstache <task>` if the user wants the full workflow.
