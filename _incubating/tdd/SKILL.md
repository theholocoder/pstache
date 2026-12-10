---
name: tdd
description: "Test-driven development. Use when building a feature or fixing a bug test-first, when the user mentions red-green, a failing test, a regression test or integration tests, or when another skill implements behavior."
metadata:
  cost: inline
---

# Test-driven development

TDD is the red → green loop. This skill is the reference that makes the loop produce tests worth keeping: what a good test is, where tests go, the anti-patterns, and the rules of the loop. Every section applies on every cycle.

Read the project's glossary (the path is in `docs/agents/domain.md`, else `GLOSSARY.md`) so test names match the domain language, and respect the ADRs in the area you touch.

## What a good test is

Tests verify behavior through public interfaces, not implementation details. Code can change entirely; tests shouldn't. A good test reads like a specification: "user can checkout with valid cart" says what capability exists, and it survives refactors because it doesn't care about internal structure.

See [references/tests.md](references/tests.md) for examples and [references/mocking.md](references/mocking.md) for when to mock.

## Seams: where tests go

A **seam** is the public boundary you test at: the interface where you observe behavior without reaching inside. Tests live at seams, never against internals.

**Test only at agreed seams.** Before writing a test, write down the seams under test and confirm them with the user, with a one-line note on what each catches and misses. You can't test everything; agreeing the seams puts the effort on critical paths and complex logic.

**Subagent mode.** With no user to ask, the task's acceptance criteria are the agreed seams. Derive the seams from them before the first test, and list any seam you added or moved in your final answer.

When the interface itself is in question (how deep the module is, where the seam belongs), load the `codebase-design` skill for the vocabulary.

## Anti-patterns

- **Implementation-coupled.** Mocks internal collaborators, tests private methods, or verifies through a side channel (querying the database instead of the interface). The tell: the test breaks on a refactor that kept behavior.
- **Tautological.** The assertion recomputes the expected value the way the code does (`expect(add(a, b)).toBe(a + b)`), so it passes by construction. Expected values come from an independent source: a known-good literal, a worked example, the spec.
- **Horizontal slicing.** All tests first, then all code. Bulk tests verify imagined behavior and lock in structure before you understand it. Work in vertical slices: one test, one implementation, repeat.

## Rules of the loop

- **Red before green.** Write the failing test, run it, and check it fails for the intended reason. A test that passes, or fails for an unrelated reason, is fixed before any production code changes.
- **Then green.** Write only enough code to pass. No speculative features.
- **One slice at a time.** One seam, one test, one minimal implementation per cycle.
- **Never bend a test to the code.** Don't change or weaken an assertion to match a wrong implementation.
- **Refactoring is not part of the loop.** It belongs to review.

## When a test is impractical

Prefer no new test over a bad one: a test that mostly tests mocks, encodes implementation details, depends on timing, or needs heavy infrastructure for a small fix. Use the closest executable check instead (a targeted script, a reproduction command, a browser run) and say why.

## Report

Name the failing-before test and the failure it printed, then the passing-after run. If you could not show a failing-before state, say why and name the check you used instead.
