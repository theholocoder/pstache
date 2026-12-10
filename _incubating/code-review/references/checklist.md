# Review checklist

| # | Axis | What to look for, at minimum |
|---|---|---|
| 1 | Correctness | Logic errors, wrong conditions, off-by-one, wrong data mapping, broken invariants, unhandled null, empty or huge input, encoding, time zones, concurrency, idempotence, partial failure, resource leaks. Trace at least one real input end to end through the changed code. |
| 2 | Spec | Required but missing or partial; present but not asked for (scope creep); implemented wrongly. Quote the spec line. Each acceptance criterion gets met or not met, with evidence (test name, command output, `path:line`). |
| 3 | Tests | Tests for the new behavior and each bug-prone branch. Do they assert behavior or only run code? Missing edge cases? Tests weakened to pass? Did they run? |
| 4 | Security | Secrets in code, images or logs; injection (SQL, shell, path, template); authorization and authentication checks; unsafe defaults; unpinned or untrusted dependencies; input validation at trust boundaries. |
| 5 | Error handling and operability | Failure of external calls, clear error messages, logs a person can act on at 3 AM, no silent catch-all, retry and rollback behavior, config from the environment. |
| 6 | Standards and conventions | Documented repo standards (cite file and rule), commit conventions, then the smell baseline. Skip what tooling already enforces. |
| 7 | Docs and migration | README, CHANGELOG, ADR updated when behavior, commands, env vars or schemas change; reversible migrations; breaking changes flagged. |

## Smell baseline

From Fowler, *Refactoring*, chapter 3. A judgment call, MINOR at most; a documented repo standard overrides it.

- **Mysterious name**: doesn't reveal what it does or holds. Rename it; if no honest name comes, the design is unclear.
- **Duplicated code**: the same logic shape in several places. Extract it.
- **Feature envy**: a method that uses another object's data more than its own. Move it there.
- **Data clumps**: the same fields or parameters travel together. Bundle them in one type.
- **Primitive obsession**: a primitive stands in for a domain concept. Give it a small type.
- **Repeated switches**: the same switch on the same type recurs. One map, or polymorphism.
- **Shotgun surgery**: one change forces scattered edits. Gather what changes together.
- **Divergent change**: one module changes for unrelated reasons. Split it.
- **Speculative generality**: hooks or abstractions the spec doesn't need. Delete them.
- **Message chains**: long `a.b().c().d()` walks. Hide the walk behind one method.
- **Middle man**: a function that mostly delegates. Call the target directly.
- **Refused bequest**: a subclass ignores most of what it inherits. Use composition.
