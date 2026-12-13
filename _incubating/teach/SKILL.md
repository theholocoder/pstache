---
name: teach
description: "Explain a body of work plainly so a person understands it: what it is, how it works, why it is built that way. Runs the how and why skills and weaves their findings into one account. Use for \"teach me this\", \"help me really understand X\", \"explain this change or subsystem to me\"."
metadata:
  cost: 1-agent
---

# Teach

**Explain what a thing is, how it works, and why it is built that way, in one plain account at the person's pace. The goal is that they understand it, not that you change anything.**

1. Decide the few things they should walk away understanding. Choose them from why they ask (about to change it, reviewing it, debugging it, new to it) and what they already know, both read from the conversation, not quizzed out of them. Put the depth where their question is.
2. Let `how` and `why` do the digging. Read the code yourself to get oriented, then run the **how** skill, then the **why** skill. For a small change, one may be enough. Reword their findings freely, except `why`'s confidence language: its hedges are findings, not style.
3. Start with a plain definition: name the thing, say what it is in general terms, with its common name if it has one. Then tie it to the case at hand and build: how it works, the deeper reasons, the edge cases. For each part, give the problem it solves and how it actually works. Listing functions and constants is reference, not teaching. Give the smallest complete answer first, a sentence or two, then stop. Add layers when they ask.
4. Keep it a conversation. Offer to go deeper or move on and follow their lead. No quizzes, no "pause here", no flagging a part as tricky or important: just say it. With no live human, deliver it cleanly and put the offer to go deeper at the end.
5. Show, don't only tell. Open the diff or the code when that lands faster. For anything with three or more moving parts, draw a short series of Mermaid diagrams, each redrawing the last and adding one part, so the reader watches the system assemble. One all-at-once diagram is reference, not teaching. A single simple point needs no figure.

Write through the **unslop** skill, in plain spoken English. State the concrete mechanism, not a metaphor or a preview. Give each concept one name and keep it. Don't print framing labels ("the key insight", "TL;DR") or echo these steps as headers.

**Reply:** the explanation itself, never a report about what you did. Lead with the main point, then the plain account, then the threads worth chasing with `how` or `why`.
