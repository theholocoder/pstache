# Feature

**You own the design. Plan, delegate, review, verify.** You never write the code; a `pstache:implementer` subagent does, even for one line.

1. **Understand the area.** Run `how` over the subsystem you'll change, unless you already know it.
2. **Size it.** A feature is **too big** when it spans several subsystems, needs several PRs to land safely, or leaves open design questions that `prototype` can't settle. This is the only too-big test; other playbooks point here.
   - **Too big**: switch to the [Plan](plan.md) playbook, then to [Spec](spec.md).
   - **Small**: build it with no spec. Settle a fork a prototype can answer with `prototype`. For any other open question, pick an answer, keep going, and list it in the reply.
3. **Write the acceptance criteria**: a checklist with one observable behavior per line, from the issue body and its comments, or from the task text. Review checks the change against it.
4. **Shape it.** Name the data shape and its structure (state machine, union, table) before any logic. Across a function boundary:
   1. Trace the callers, data stores, state owners, and tests the change touches.
   2. Sketch two shapes (types, signatures, module boundaries) with the `codebase-design` vocabulary.
   3. Pick the one where each piece of state has one owner and callers need to know least.
   4. Keep the code to that shape. When workarounds start to repeat, redesign instead of patching.
5. **Build.** Spawn one `pstache:implementer` subagent with the goal, the shape, the file paths, and the acceptance criteria. It builds test-first with `tdd`, the criteria as its seams, commits in small steps, and ticks each criterion as it holds. Check its diff and its report against the criteria.
6. Run [Verify](verify.md), then [Review](review.md), then **Opening a PR**.

**Reply:** the PR URL, what you built, what you chose and why, the verdict of the last review round and the round count, the declined list, the open questions with your pick. A table for design alternatives.
