# Feature

**You own the design. Plan, delegate, verify.**

1. **Understand the area.** Run `how` over the subsystem you'll change, unless you already know it.
2. **Sharpen the request** with `grill`: edge cases, impacts, vocabulary. Settle questions a prototype can answer with `prototype` instead of asking.
3. **Shape it.** Name the data shape and its structure (state machine, union, table) before any logic. Across a function boundary, use `codebase-design` to place the seams.
4. **Spec** with `spec`, then **tasks** with `tasks`.
5. **Build.** Run `implement-task` for each ready task in order, then `code-review` on the whole range; fix and re-review at most 3 rounds. For a long spec, suggest the user run `/implement <spec>`, which does the same in one go.
6. **Verify on the real surface**: the feature runs, a `verify-*` skill passes, the acceptance criteria hold.
7. Run **Opening a PR**.

**Reply:** what you built, what you chose and why, open decisions. A table for design alternatives.
