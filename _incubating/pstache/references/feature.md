# Feature

**You own the design. Plan, build, verify.**

1. **Understand the area.** Run `how` over the subsystem you'll change, unless you already know it.
2. **Sharpen the request** with `grill`: edge cases, impacts, vocabulary. Settle questions a prototype can answer with `prototype` instead of asking.
3. **Size it** with the too-big test of [the implement skill](../../implement/SKILL.md), step 1. When it is too big, write a spec with `spec` and tasks with `tasks`, then suggest the user run `/implement <spec>`. Stop there.
4. **Shape it.** Name the data shape and its structure (state machine, union, table) before any logic. Across a function boundary, use `codebase-design` to place the seams.
5. **Build** test-first with `tdd`, in this session.
6. **Verify on the real surface**: the feature runs, a `verify-*` skill passes, the acceptance criteria hold.
7. **Review** with `code-review` on the whole range. Fix and re-review as [review-loop](../../review-loop/SKILL.md) describes, at most 3 rounds.
8. Run **Opening a PR**.

`/implement <issue>` runs steps 3 to 8 in one go and opens the PR without asking.

**Reply:** what you built, what you chose and why, open decisions. A table for design alternatives.
