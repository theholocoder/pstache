---
name: blast-radius
description: "Find what a change could break outside its diff, and prove the one fact it is safe because of by running real code. Use for \"blast radius of X\", \"what could this break\", \"is this safe to merge\", or a small diff you don't trust."
metadata:
  cost: inline
---

# Blast radius

Find what a change breaks somewhere else, before it ships. Companion to `how` (what the code does) and `why` (why it is shaped that way).

Listing callers is not the job: grep does that in a second. The job is the breakage grep won't show.

## Don't trust your own writeup

A writeup that sounds right reads as convincing whether or not it is true. Find the one or two facts the change's safety depends on and get each as far down this list as is cheap. Say where it stopped.

1. You said so. Worthless on its own.
2. You pointed at the line: a real `file:line`, or the library's own source.
3. You showed the bad case can't happen, walking the failure step by step.
4. You ran it: a script or test that calls the real code and fails loud if you are wrong.
5. You reproduced it in the running app.

Step 4 is usually one small script that imports the library the app ships and calls the exact function you worry about.

## Steps

1. **Read the change.** The diff, the symbols it adds, changes and deletes, and what it now does differently, including what the diff doesn't spell out. Read the PR and its commits.
2. **Find the one fact it is safe because of.** Most risky-looking changes are safe because of a single fact, like "this call only drops cache entries that are already dead". If it holds, most risks clear at once. Spend your time here, not on a long list of maybes.
3. **Look where grep stops.** Read the source of the library you call, at its pinned version and with any local patch. Work out when things run: async ordering, teardown, framework lifecycles. Follow what a symbol search misses: JSON an API returns, a DB column, a wire format, another language reading the same bytes, a feature flag, code three hops downstream.
4. **Be honest about each risk.** Give it a real likelihood and a real cost. Keep confirmed risks; list checked-and-cleared ones separately. Cite real `file:line`. A search that finds nothing is an answer. Never invent a caller or an API.
5. **Prove the one fact.** Write a script or test that runs the real code, run it, and paste the output.

## Reply

- **What it does.** What changed, including the non-obvious part.
- **The one fact it is safe because of.** State it, the step you got it to, and the proof. If you couldn't prove it, write "unproven".
- **Risks.** How each breaks, `file:line`, likelihood and cost, how to check. Paste the proof for those that matter.
- **Cleared.** What you checked and why it is fine.
- **Before you merge.** The cheapest test or repro that catches the real bug, including the script you wrote.

Write it through `unslop`.
