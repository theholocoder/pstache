---
name: create-skill
description: "Create a new skill or change an existing one, in the pstache repo or in a project's .claude/skills/. Use when the user wants to turn a workflow into a skill, write or edit a skill, or fix a skill's description so it triggers."
metadata:
  cost: inline
---

# Create skill

Load the **writing-for-agents** skill before you write: it has the writing rules. This skill is the workflow around them.

## 1. Pick the target

- **pstache skill** (useful across projects): the pstache checkout. It is the current repo if `.claude-plugin/plugin.json` names `pstache`; else `$PSTACHE_HOME`; else ask the user for the path. Never write into the plugin cache (`~/.claude/plugins/`). New skills go to `_incubating/<name>/`; edits go where the skill lives. Follow the checkout's `AGENTS.md`.
- **Project skill** (only this repo): `.claude/skills/<name>/` in the project.

Check that no existing skill already covers it (`skills/`, `_incubating/`, `.claude/skills/`, `~/.claude/skills/`). Prefer editing one over adding one.

## 2. Capture intent

If the conversation already holds the workflow ("turn this into a skill"), extract it first: tools used, step order, corrections the user made, input and output formats. Then ask only for the gaps:

1. What should the skill let the agent do?
2. When should it trigger: which phrases and contexts?
3. What output does it produce?
4. Model-invocable or slash-only? Default model-invocable; slash-only only for a reason listed in `AGENTS.md`'s Invocation section.
5. What does it cost: `inline`, `1-agent`, or `n-agents`?

## 3. Write

- `SKILL.md` under 500 lines. Detail in `references/`, scripts in `scripts/`, templates in `assets/`, one level deep, each linked from `SKILL.md` with when to read it.
- The description carries every trigger: what the skill does, then when to use it, trigger words first. The body never repeats "when to use".
- Imperative instructions. Explain why a rule matters instead of shouting MUST.
- Host-neutral wording where a plain phrase works ("spawn a read-only subagent", "ask the user"). Claude Code specifics go in frontmatter.
- Apply the **unslop** skill to the prose.

## 4. Check

For a pstache skill, from the checkout root:

```bash
python3 scripts/check-skills.py
```

Fix every failure. Add a line to `CHANGELOG.md` under `Unreleased`. When promoting to `skills/`, also add the README index row.

To try an incubating skill: `ln -s "$PWD/_incubating/<name>" ~/.claude/skills/<name>`, then start a new session. Ask before creating the symlink: it changes global config.

Test it on two or three real prompts: one that should trigger it, one that should not. If it does not trigger, sharpen the description. Do not commit unless the user asks.
