# Authoring rules

pstache targets Claude Code first. Other agents (OpenCode, pi) are a bonus: keep skill bodies host-neutral where a plain phrase works ("spawn a read-only subagent", "ask the user"), and put Claude Code specifics in frontmatter and `agents/`.

## Layout

- One skill per folder: `skills/<name>/SKILL.md`. `name` equals the folder name (lowercase, digits, hyphens, 64 characters max).
- Keep `SKILL.md` under 500 lines. Put detail in `references/`, helpers in `scripts/`, templates in `assets/`, one level deep.
- New work starts in `_incubating/`. To try an incubating skill, symlink it: `ln -s "$PWD/_incubating/<name>" ~/.claude/skills/<name>`. Promote it to `skills/` after one real use, and remove the symlink.
- Retired skills move to `_deprecated/` with a note in its README.
- Subagent definitions live in `agents/`. The plugin manifest lives in `.claude-plugin/`.
- Update the README skill index and `CHANGELOG.md` with every change to `skills/` or `agents/`.

## Frontmatter

- Allowed fields: `name`, `description`, `license`, `compatibility`, `metadata`, and the Claude Code fields `disable-model-invocation`, `argument-hint`, `context`, `agent`, `allowed-tools`. No other host's fields.
- Quote `description`. State what the skill does and when to use it, with trigger words first. 1024 characters max.
- Set `metadata.cost` on every skill: `inline` (no subagent), `1-agent`, or `n-agents`.

## Invocation

Skills are model-invocable by default. Set `disable-model-invocation: true` only when at least one holds:

1. Cost: the skill fans out to 3 or more subagents, loops, or runs unattended for long.
2. Side effects outside the working tree: it installs hooks, edits skills, or writes global config.
3. Reaction only: it makes sense only as the user's reply to the last message.
4. Entry point: it switches the session into a full workflow, and the user chooses when (`pstache`).

A skill that another skill calls stays model-invocable. Claude Code refuses to load a `disable-model-invocation` skill through the Skill tool, even from inside another skill.

## Tokens and models

- One model. Never ask another vendor's model or a panel of models for a second opinion. A subagent runs on the session model unless its agent file sets `model: sonnet` or `model: haiku` for read-only work.
- Spawn a subagent only for independence (reviewing code the session wrote) or to keep bulk output out of the main context.
- A skill that spawns more than 2 subagents takes a count argument, defaults to 2, and is not model-invocable.

## Checking a skill

- `scripts/check-skills.py` checks every `SKILL.md` in `skills/` and `_incubating/` against the rules above. Run it before each commit.
- `scripts/skill-usage.py --days 14` counts skill loads from Claude Code transcripts and the OpenCode database, split into model loads and slash commands, and lists pstache skills with no load. A model-invocable skill that never loads needs a better description.
