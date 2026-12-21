# Bug fix

**You own the fix. Every shipped line traces to runtime evidence.** You reproduce and lead the hunt for the cause; a `pstache:implementer` subagent writes the test and the fix. A change that "might help" is a hypothesis, not a fix; it doesn't ship. When evidence refutes a hypothesis, revert what it motivated. The smallest change the evidence justifies ships.

1. **Reproduce it yourself** with an executable check: a failing test, a script, a `verify-*` skill, a browser run. Don't hand the repro to the user. If it won't reproduce, tighten the conditions or instrument until it does. A bug you can't reproduce, you can't prove fixed.
2. **Find the cause** with the `diagnose` skill: build the feedback loop, form hypotheses, cut the problem space in half each pass, read real state. Use `why` for regression history. Hand bulk legwork (wide searches, parsing large traces or logs) to a read-only subagent and keep its findings. Confirm the mechanism with runtime evidence before planning the fix.
3. **Plan the fix.** Across a function boundary, shape it first. When the fix is too big by the test in [Feature](feature.md), step 2, follow that step.
4. **Delegate the fix** to one `pstache:implementer` subagent: the repro, the root cause, the planned fix, and `tdd` with the repro as the failing test. It commits the failing test before or with the fix, so history shows red then green. Check its diff.
5. Run [Verify](verify.md), then [Review](review.md), then **Opening a PR**. Verify passes only when the original repro passes on the surface where it failed. Unit tests show branch behavior, not that the bug is gone.

**Reply:** the PR URL, what was broken, the root cause, the fix, how you verified, the verdict of the last review round and the round count, the declined list, the open questions with your pick. Paste the failing-then-passing output verbatim.
