---
name: engineering-principles
description: "Use before writing, changing, refactoring, reviewing, or debugging code; before choosing a data model, type, module boundary, or API; before planning a migration or multi-step change; and before declaring a task done. The engineering rules of this stack: smallest change, data shape first, root causes, proof against the real artifact, and 20 more. Read the table, then only the 1 to 3 principles that change the decision."
metadata:
  cost: inline
---

# Engineering principles

Decision rules, not procedures. Scan the table for the rows whose "apply when" matches the work in front of you. The one-line rule is usually enough; open the reference when the call is close or you need the signs that you skipped it.

When a principle changed a decision, name it in your final reply with the choice it changed. Name only principles you actually applied.

## Core

| Principle | Apply when | Rule |
|---|---|---|
| [laziness-protocol](references/laziness-protocol.md) | refactoring, judging diff size, tempted to add a layer | Prefer deletion and the smallest change that solves the problem. |
| [subtract-before-you-add](references/subtract-before-you-add.md) | sequencing an addition, refactor, or rewrite | Remove dead code and redundant checks first, then build on the simpler base. |
| [foundational-thinking](references/foundational-thinking.md) | before writing logic | Pick the data structures and the verification scaffold first; the code follows. |
| [redesign-from-first-principles](references/redesign-from-first-principles.md) | a new requirement meets an existing design | Redesign as if the requirement had been there from day one; don't bolt it on. |
| [minimize-reader-load](references/minimize-reader-load.md) | code is hard to trace | Count the layers between question and answer; collapse one-caller wrappers, shrink mutable scope. |
| [build-the-lever](references/build-the-lever.md) | any non-trivial edit, migration, analysis, or check | Build the script, codemod, or check that does or proves the work; it is what a reviewer reruns. |
| [outcome-oriented-execution](references/outcome-oriented-execution.md) | a planned rewrite with phase boundaries | Converge on the target; no throwaway compatibility code to keep every intermediate state smooth. |

## Design, types, and state

| Principle | Apply when | Rule |
|---|---|---|
| [model-the-domain](references/model-the-domain.md) | stateful logic, many branches, a shape assumption repeated across files | Encode the domain in a structure (state machine, union, table) instead of scattered conditionals. |
| [type-system-discipline](references/type-system-discipline.md) | designing types or signatures | Make illegal states unrepresentable, brand primitives, parse at the boundary, exhaust variants. |
| [boundary-discipline](references/boundary-discipline.md) | wiring validation, errors, or framework adapters | Guard at system boundaries, trust types inside, keep business logic in pure functions. |
| [migrate-callers-then-delete-legacy-apis](references/migrate-callers-then-delete-legacy-apis.md) | a new internal API while old callers exist | Migrate every caller and delete the old API in the same wave. |
| [make-operations-idempotent](references/make-operations-idempotent.md) | commands, lifecycle steps, loops that face crashes and retries | Derive each step from the current state so any number of runs converges. |
| [separate-before-serializing-shared-state](references/separate-before-serializing-shared-state.md) | concurrent writers to one file, branch, or key | Give each writer its own target first; lock only when one shared writer is a real invariant. |
| [exhaust-the-design-space](references/exhaust-the-design-space.md) | a novel UI or architecture decision with no precedent | Build 2 or 3 competing prototypes and compare before committing. |
| [experience-first](references/experience-first.md) | product, UX, or scope tradeoffs | Choose the user's experience over implementation convenience; fewer, polished features. |

## Verification

| Principle | Apply when | Rule |
|---|---|---|
| [prove-it-works](references/prove-it-works.md) | before declaring done | Check the real artifact (run it, read the value, inspect the diff), not a proxy or "it compiles". |
| [test-behavior-not-implementation](references/test-behavior-not-implementation.md) | writing, changing, or keeping a test | Assert what the code's users observe, so refactors keep tests green. |
| [sequence-verifiable-units](references/sequence-verifiable-units.md) | multi-step work, stacking commits or PRs | Small units, each ending in a checked state, ordered so the sequence proves itself. |
| [explain-the-number](references/explain-the-number.md) | measuring, or trusting a number you measured | Find the limiter and keep the run count and spread with the number before acting on it. |

## Debugging

| Principle | Apply when | Rule |
|---|---|---|
| [fix-root-causes](references/fix-root-causes.md) | debugging | Fix where the system first went wrong; a guard is a fix only for a legitimate state. |
| [attack-the-premise](references/attack-the-premise.md) | two fixes sharing one assumption failed the same check | Write the shared premise down and test it before the next fix. |

## Working as an agent

| Principle | Apply when | Rule |
|---|---|---|
| [never-block-on-the-human](references/never-block-on-the-human.md) | tempted to ask "should I do X?" on reversible work | Do it and explain; confirm only irreversible actions (push, delete data, send messages). |
| [guard-the-context-window](references/guard-the-context-window.md) | large outputs, long files, fan-out | Send bulk reading to subagents; keep summaries, not payloads, in the main thread. |
| [encode-lessons-in-structure](references/encode-lessons-in-structure.md) | the same correction or instruction comes up twice | Turn it into a type, lint, check, or script instead of more text. |
