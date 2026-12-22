# Verify

The code playbooks run this step after the build, then **Review**, then **Opening a PR**.

1. Run the linters, the typecheck, the full test suite, and each `verify-*` skill (`.claude/skills/verify-*/SKILL.md`) that covers the change. If none covers it, say so.
2. Run the change for real: a browser run for UI, the command for a CLI, a request for an API. For a bug, the original repro passes in the place where it failed. "Inconclusive" or a different surface is not a pass.
3. Give every failure, with its output, to a `pstache:implementer` subagent that commits the fix, then run the failing check again. Fix everything before review.
