# Refactoring

**You own the contract. The structure changes; the behavior doesn't.** A refactor that smuggles in a behavior change loses its safety net. If the cleanup reveals a missing feature or a bug, split it out and ship the structural change first. A redesign is allowed, but name it and switch to Feature. You choose the pin and the target; `pstache:implementer` subagents write the code.

1. **Pin the behavior.** Learn the contract (`how`), then have an implementer write a characterization test, snapshot, or equivalence script that captures current behavior before anything moves. Typecheck and lint are not a pin.
2. **Name the missing structure** (model-the-domain): a state machine over scattered booleans, a table over spread-out branches, a typed model over repeated shape assumptions. Clear, local, boring code stays.
3. **Name the target shape** if built today (foundational-thinking, redesign-from-first-principles). Across a function boundary, use `codebase-design`.
4. **Subtract first.** Delete dead code, one-caller wrappers, redundant validators, orphan references. The smallest change that reaches the target ships.
5. **Move in small steps**, each one an implementer's unit that keeps the pin green. Check each diff before the next. For an API reshape, migrate every caller and delete the old API in the same wave. No shims, no parallel old and new paths.
6. **Prove behavior is unchanged** on the real artifact: rerun the pin, diff old and new outputs for larger reshapes.
7. **Check it earned its place**: fewer layers between question and answer, less hidden state. If reader load didn't drop somewhere, revert.
8. **Commit in ordered slices**: subtraction, then reshape, then cleanup, each green.
9. Run [Verify](verify.md), then [Review](review.md), then **Opening a PR**.

**Reply:** the PR URL, the structure that changed, the pin, the equivalence proof, the reader-load gain, what shipped and what got reverted, the verdict of the last review round and the round count, the declined list, the open questions with your pick.
