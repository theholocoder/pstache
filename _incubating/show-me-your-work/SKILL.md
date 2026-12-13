---
name: show-me-your-work
description: "Keep a reviewable decision trail for long or unattended work: a TSV log, one row per decision (what, why, evidence, result), audited against the transcript at the end. Use for autonomous or multi-phase runs, work a human reviews after stepping away, or when another skill asks for an audit trail."
metadata:
  cost: inline
---

# Show me your work

Keep one canonical log.

## Format

One TSV file, one row per decision. Cells stay single-line. Evidence is a pointer, not prose. Start from [the header](references/decision-log-template.tsv). Columns:

- **ts**: ISO 8601 timestamp.
- **phase**: the phase or workstream.
- **decision**: what was chosen or done, one line.
- **why**: the reason in plain words.
- **evidence**: commit SHA, PR number, `file:line`, or an artifact path. Never a paragraph.
- **result**: the outcome or predicate state: `tests green`, `reverted`, `INCONCLUSIVE`, `open`.

```
ts	phase	decision	why	evidence	result
2026-05-24T09:02:00Z	frame	counted the work first, about 100 components	wanted the size before a long run	commit 3a9f1c2	found 5 blockers to sort out first
2026-05-24T11:15:00Z	widget	moved the widget styles without changing the look	keep the change small and the result identical	commit 7c21e0a, pixel-diff 0	identical, tests pass
2026-05-24T12:30:00Z	widget	threw out a worker's output because its screenshots were blank	checked the files instead of its summary	worktree reset	reverted, tightened the brief
```

## Logging a row

```bash
scripts/log.sh <logfile> <phase> <decision> <why> <evidence> <result>
```

It stamps `ts`, writes the header on first use, strips tabs and newlines, and quotes cells a spreadsheet would read as formulas. Write rows the way you'd tell a teammate what you did (the **unslop** skill applies).

Log decision points, not every action: a fork chosen, a unit done with its verification result, a pivot or revert with its trigger, a blocker, a gate fixed. One row per loop iteration.

When a new session adds to a log that already has rows, its first row has phase `start` and names the session. Use `start` for nothing else.

## Where it lives

`decisions.tsv` in the work dir, or `.audit/<task-slug>.tsv` when several efforts run at once. Not committed by default; commit it when a reviewer needs the trail to trust the result.

## Rules

- Append-only. A wrong call gets a new row that supersedes it. Never edit or delete rows.
- Prefer evidence produced by committed scripts over one-offs.

## Audit before handing back

Check the log told the truth. Walk this session's rows against what happened (in Claude Code, the transcript is the newest `~/.claude/projects/<workspace>/*.jsonl`; never read other workspaces):

- Every row maps to a real decision or action, and its evidence resolves and shows what it claims.
- A fork, pivot, or abandoned approach that shaped the work but isn't logged is a gap: add it.

Correct the log, not the story: add superseding rows, never edit.

End the reply with an **Attention** section: rows with weak evidence, verification claimed without proof, choices that look risky in hindsight, and anything a skim would miss. "No flags" is a valid value.

Render it with `column -s$'\t' -t decisions.tsv`; GitHub renders a committed TSV as a table.
