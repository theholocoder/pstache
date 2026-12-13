---
name: why
description: "Explain why code is the way it is, from the record: commits, PRs, issues, ADRs. Use for \"why does X work this way\", \"why did we pick Y\", design rationale, regressions, postmortems, or data-backed thresholds. Use how for runtime behavior."
metadata:
  cost: inline
---

# Why

Answer from the record, not the code. Read the commits and PR discussions that introduced the target and each later change, then other sources if the trail is thin. Cite what the authors wrote, mark your own inferences as inferences, and say what the record does not answer. Follow [epistemics.md](references/epistemics.md) for confidence tiers and phrasing.

## 1. Anchor

If the target is vague, guess from the conversation, state the guess in one line, and go. Collect file paths, line ranges, key symbols, and the commits touching them:

```bash
git blame -L <start>,<end> <file>
git log --follow --oneline -- <file>
git log -1 --format=%B <commit>
git log -S '<symbol or constant>' --oneline
```

Do not stop at the last commit. The current shape is often the accretion of earlier decisions: trace back to the commit that introduced it.

## 2. Read the record

- PRs: `gh pr list --search <commit sha> --state merged`, then `gh pr view <n> --comments`.
- Issues linked from commits or PRs: `gh issue view <n> --comments`.
- ADRs and the glossary (paths in `docs/agents/domain.md`, or `docs/adr/` and `GLOSSARY.md`).
- Code comments and tests added with the change.

## 3. Answer

Sections: The Question, The Code in Question, What We Found (direct citations), What We Can Reasonably Infer, Competing Hypotheses, What We Don't Know, Sources Consulted (one line per source, including those that returned nothing). Keep the confidence language intact.
