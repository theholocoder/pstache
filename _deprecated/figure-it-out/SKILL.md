---
name: figure-it-out
description: "Design and run an auditable workflow when no pstache playbook fits: a large migration, an ambitious multi-part change, or work reviewed after stepping away. Scales rigor to the task, runs a hypothesis loop, logs decisions. Use for /figure-it-out [workers] <task>."
argument-hint: "[workers] <task>"
disable-model-invocation: true
metadata:
  cost: n-agents
---

# Figure it out

Task: `$ARGUMENTS`. A leading number caps parallel workers (default 2).

When the task matches no playbook, design one. The deliverable before any code is the workflow itself: phases that scale rigor to the task, run the scientific method, and leave a decision trail a human can audit.

Load the **engineering-principles** skill first. Open a todo list with the phases below.

## Phase A: Frame

Ground first, then commit. Don't start until you can state:

- The definition of done as a falsifiable predicate (prove-it-works).
- Scope, quantified: rough units and effort, plus the blockers grounding surfaced.
- The rigor level, biased high. One-way doors and wide blast radius get more gates and artifacts; reversible low-stakes steps get fewer.

Present the framing and trade-offs before a long run. Reversible work proceeds (never-block-on-the-human), but a multi-hour run earns one checkpoint with the user.

## Phase B: Design the workflow

Split into atomic, independently landable units. Riskiest unknown first. Scaffold and verification before features (foundational-thinking).

- Build the verification harness before the work, with a baseline captured from the pre-change state, so each check reads "old value vs new value".
- For one-way-door design decisions, run the **architect** skill. Skip it for mechanical work whose shape is already concrete.
- Parallelize only across seams, each worker in its own worktree or branch (separate-before-serializing-shared-state), never more workers than the cap.
- Write the phase list down. That list is what the human reviews.

Add the designed steps to the todo list between Phase C and Phase D.

## Phase C: Run the loop

Each unit is an experiment: state the hypothesis, make the smallest change, measure against the predicate on the real artifact, keep it if it advanced, revert if not. Verify each unit before the next (sequence-verifiable-units).

- Verify by inspecting the artifact, never a self-report. When something passes too easily, suspect the observation before the system.
- If a worker games a gate, reset and tighten its brief. If the gate itself is wrong, fix the gate in its own commit.
- A verdict is VERIFIED, NOT VERIFIED, or INCONCLUSIVE. Inconclusive is not a pass.

## Phase D: Keep the audit trail

Log the run with the **show-me-your-work** skill, a row as each step lands. Commit the trail when the reviewer needs it to trust the result.

## Phase E: Verify and hand back

Check the whole against the Phase A predicate on the real product, not just the harness. Run the **code-review** skill on the range. Encode any recurring correction as a check, lint, or script (encode-lessons-in-structure). Never push.

**Reply:** the workflow you designed, the rigor level and why, the trail path, what is verified against the predicate, and what is still open.
