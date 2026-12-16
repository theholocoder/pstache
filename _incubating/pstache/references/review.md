# Review

**You own the triage. A fresh reviewer finds; you decide what each finding is.** Run **rounds** until one is **clean**, at most 3, one after another.

Two ways in:

- **Step of a code playbook** (Bug fix, Feature, Refactoring, Spec): run **Unattended**. The fixed point is `BASE`. The spec is the issue or the spec; add the acceptance criteria to the brief, and for a task given as text, the text too. The playbook says who fixes the must-fixes; by default, you fix them in this session.
- **Routed on its own** ("review my branch and fix until clean"): the fixed point is the one the user gives, else the merge-base with the branch's PR base, else with the default branch. Commit pending work first so the review sees it. The spec is the PR's linked issue, if any. Add the user's feedback since the spec to the brief; it overrides the spec. At the end, ask the user the open questions. Don't open a PR.

## A round

1. **Review.** Run the `code-review` skill, which runs in a fresh reviewer subagent: round 1 on `BASE..HEAD`, later rounds on `<last reviewed HEAD>..HEAD` with the open findings of the last report (re-review mode). In the brief, add the **declined list** so far and the **open questions** marked "awaiting the user, don't re-raise". The session or agent that wrote the code never reviews it.
2. **Triage.** Check every finding against the code; reviewers can be wrong. Each one is:
   - **must-fix**: a BLOCKER or MAJOR, or any real bug, unmet requirement, or breach of a documented standard, however narrow;
   - **polish**: optional, but cheap and worth it;
   - **declined**: false against the code, or settled by the user in this conversation. Quote the user's words or the code that settles it. Only the user can waive a BLOCKER or MAJOR;
   - **open question**: any other reason not to fix it (scope, "not asked", pre-existing, rare). Write down what you'd pick and why. It doesn't block the round.

   A smell the branch repeats is in scope, even where older copies predate the branch.
3. **Fix** must-fixes and polish. A bug gets a failing test first (`tdd`). Run typecheck and the full test suite, then commit.

A round is **clean** when the verdict is APPROVE and triage found no must-fix. A must-fix means another round, since its fix is unreviewed; polish alone doesn't.

Stop early and ask the user when a must-fix needs their decision (two requirements clash) or comes back after two fixes: say which, and what you'd pick.

**If round 3 still has must-fix findings, stop.** Don't push and don't open the PR. Keep the commits local and report the open findings in chat, each with its file and line.

## Unattended

Inside a code playbook, the brief carries no user feedback and you ask the user nothing about the open questions or the declined list. Keep both, each open question with your pick, for the playbook's final reply. The early stops still go to the user.

The PR body never mentions the review. The verdict, the round count, the declined list, and the open questions go in the final reply only.

**Reply** (routed on its own): rounds taken and whether the last was clean; what was fixed, user-visible first; the declined list, each with its quote; the open questions, one question each, your pick first and marked recommended. Fix what the user picks before finishing.
