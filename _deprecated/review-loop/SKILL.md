---
name: review-loop
description: "Loop code review and fixes on the current branch until a round comes back clean, at most 3 rounds. Use for /review-loop, or when the user asks to fix review findings and review again until it is clean."
argument-hint: "[BASE]"
disable-model-invocation: true
metadata:
  cost: n-agents
---

Run **rounds** until one is **clean**, at most 3. The user hears from you once, at the end.

The fixed point is `$ARGUMENTS` if given, else the merge-base with the branch's PR base (the default branch without a PR). Commit pending work first so the review sees it. The spec is the PR's linked issue, if any.

## A round

1. **Review.** Run the **code-review** skill: round 1 on `BASE..HEAD`, later rounds on `<last reviewed HEAD>..HEAD` with the open findings of the last report (re-review mode). In the brief, add the user's feedback since the spec (it overrides the spec), the **declined list** so far, and the **open questions** marked "awaiting the user, don't re-raise".
2. **Triage.** Check every finding against the code; reviewers can be wrong. Each one is:
   - **must-fix**: a BLOCKER or MAJOR, or any real bug, unmet requirement, or breach of a documented standard, however narrow;
   - **polish**: optional, but cheap and worth it;
   - **declined**: false against the code, or settled by the user in this conversation. Quote the user's words or the code that settles it. Only the user can waive a BLOCKER or MAJOR;
   - **open question**: any other reason not to fix it (scope, "not asked", pre-existing, rare). Write down what you'd pick and why. It doesn't block the round.

   A smell the branch repeats is in scope, even where older copies predate the branch.
3. **Fix** must-fixes and polish. A bug gets a failing test first (**tdd** skill). Run typecheck and the full test suite, then commit.

A round is **clean** when the verdict is APPROVE and triage found no must-fix. A must-fix means another round, since its fix is unreviewed; polish alone doesn't.

Stop early when a must-fix needs the user's decision (two requirements clash) or comes back after two fixes: say which, and what you'd pick.

## Report

- Rounds taken, and whether the last was clean.
- What was fixed, user-visible first.
- The declined list, each with its quote.
- The open questions: ask the user, one question each, your pick first and marked recommended. Fix what the user picks before finishing.

## Unattended

When another skill runs this loop, that skill is the caller. The brief carries no user feedback. Return the report to the caller and let the caller decide where the open questions and the declined list end up; ask the user nothing about them. The early stops still go to the user.
