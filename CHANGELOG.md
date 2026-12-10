# Changelog

## Unreleased

- Add repo skeleton: `skills/`, `_incubating/`, `_deprecated/`, `AGENTS.md`.
- Rewrite `AGENTS.md`: Claude Code frontmatter fields, model invocation by default, `metadata.cost`, one model per session.
- Add plugin and marketplace manifests in `.claude-plugin/`.
- Add `implementer` and `reviewer` agents.
- Add `scripts/skill-usage.py` to count skill loads.
- Add `scripts/check-skills.py` to check skills against `AGENTS.md`.
- Incubate `tdd`: axiocoders version, plus failing-for-the-right-reason, no-test-over-bad-test and evidence rules from pstack.
- Incubate `unslop`: pstack wording (stable rule numbers), model-invocable, plus rule 34 on code comments.
- Incubate `setup`: per-repo tracker (GitHub issues or local markdown) and domain-docs config, adapted from Matt Pocock's setup without triage labels.
- Incubate `spec`: Matt Pocock's to-spec, publishing to the tracker from `setup`.
- Incubate `tasks`: Matt Pocock's to-tickets, publishing GitHub sub-issues with native blocking edges, or local files.
- Incubate `implement-task`: axiocoders version, forked on the `implementer` agent, task from GitHub issues or local files instead of TASK artifacts.
- Incubate `code-review`: axiocoders checklist and binding verdict, forked into the `reviewer` agent, spec from GitHub issues, no review file and no score.
- Incubate `implement`: axiocoders orchestrator over GitHub sub-issues or local tasks, slash-only, review capped at 3 rounds.
- Incubate `pr`: Matt Pocock's pr template with the axiocoders screenshot rules, for GitHub.
- Incubate `engineering-principles`: one skill with a table of 24 principles (13 from axiocoders, 11 new, all resynced to pstack v0.15.51 wording) and one reference file each.
- Incubate `pstache`: slash-only entry point (`/pstache <task>`), one router with ten playbooks (bug fix, feature, refactoring, opening a PR, handling PR feedback and authoring a skill from axiocoders, adapted to GitHub; investigation, perf issue, session pickup and pause safely from pstack). Keeps the `Playbook: <name>` first line.
- Incubate `grilling`: Matt Pocock's grilling, rounds over the decision frontier.
- Incubate `domain-modeling`: Matt Pocock's version, GLOSSARY.md and ADRs in markdown.
- Incubate `research`: Matt Pocock's version, one background agent.
- Incubate `prototype`: Matt Pocock's throwaway logic and UI prototypes.
- Incubate `handoff`: Matt Pocock's version, slash-only.
- Incubate `writing-for-agents`: Matt Pocock's version, plus a pointer to the pstache invocation rules.
- Incubate `diagnose`: Matt Pocock's diagnosing-bugs with its HITL loop script.
- Incubate `codebase-design`: deep-module vocabulary, axiocoders copy of Matt Pocock's version.
- Cap `codebase-design`'s design-it-twice at 2 sub-agents by default.
- Incubate `grill`: grilling plus domain-modeling in one session, then offers spec.
- Incubate `how`: pstack version, inline for narrow questions, else one read-only subagent with the axiocoders section list.
- Incubate `why`: pstack's record-first version with git and gh commands and the epistemics reference, no MCP fan-out.
- Incubate `teach`: pstack version, runs how then why, Mermaid build-up diagrams instead of generated images.
- Incubate `architect`: pstack version, codebase-design's design-it-twice instead of arena.
- Incubate `restate`: merges axiocoders bro and restate with Matt Pocock's wait-what, slash-only.
- Incubate `resolve-merge-conflicts`: axiocoders version with gh lookups, no abort unless asked.
- Incubate `git-guardrails`: Matt Pocock's git-guardrails-claude-code, slash-only.
- Incubate `technical-writing`: axiocoders version (the fuller form of pstack's).
- Incubate `create-skill`: axiocoders workflow retargeted at the pstache checkout or project skills, writing rules from writing-for-agents.
