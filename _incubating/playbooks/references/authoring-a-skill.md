# Authoring a skill

**You own the skill's wording.** Agent-facing prose has a higher bar than human prose: every sentence becomes an instruction.

1. Use `create-skill`, and follow `writing-for-agents`.
2. In the pstache repo, follow its `AGENTS.md` and run `scripts/check-skills.py`.
3. Test it on a real case when the skill changes behavior; skip that for pure wording.
4. Run **Opening a PR** when the skill lives in a repo.

When in doubt, delete: a sentence earns its place by changing a decision. Say what to do and skip the reason unless the rule is confusing without it. Point at structural sources (types, config, READMEs) instead of copying details that go stale. Link other skills by name instead of restating them.

**Reply:** what the skill does, the key design decisions, the check results.
