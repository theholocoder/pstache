---
name: resolve-merge-conflicts
description: "Resolve an in-progress git merge or rebase conflict from the intent of both sides. Use when a merge, rebase, or cherry-pick stops on conflicts, or the user asks to fix conflicts."
metadata:
  cost: inline
---

1. **See the current state.** `git status`, the operation in progress (merge, rebase, cherry-pick), the conflicting files, and the commits on each side.
2. **Find the primary sources for each conflict.** Read the commit messages on both sides, the PRs (`gh pr list --search <sha> --state merged`, `gh pr view <n>`), and the linked issues. Understand why each change was made.
3. **Resolve each hunk.** Preserve both intents where possible. Where they are incompatible, pick the one that matches the goal of the merge and note the trade-off. Do not invent new behavior. Do not `--abort` unless the user asks.
4. **Run the project's checks**, typically typecheck, then tests, then format. Fix what the merge broke.
5. **Finish.** Stage the resolved files and continue: `git commit` for a merge, `git rebase --continue` until every commit is applied for a rebase. Report each trade-off from step 3.
