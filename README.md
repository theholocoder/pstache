<p align="center">
  <img src="assets/logo.svg" alt="pstache logo" width="160">
</p>

<h1 align="center">pstache</h1>

<p align="center">Pronounced "pistache". TheHolocoder's AI skills stack, built to evolve.</p>

> Temporary README. Everything here is a work in progress.

## What is this?

pstache is the set of AI skills I use every day on my projects: reusable instructions that guide coding agents through planning, implementing, reviewing and verifying work.

The stack is never finished. Skills are added, reshaped and removed as my workflow changes.

## Inspirations

- [pstack](https://github.com/cursor/plugins/tree/main/pstack) by poteto
- [Skills For Real Engineers](https://github.com/mattpocock/skills) by Matt Pocock

Copied and adapted text keeps its original license notices in [licenses/](licenses/).

The name is a pun: pstack + moustache, and "pstache" read with the French "p" sounds like *pistache*.

## Install

In Claude Code:

```
/plugin marketplace add theholocoder/pstache
/plugin install pstache@pstache
```

From a local clone, add the marketplace with `/plugin marketplace add <path-to-clone>` instead. To test a branch, check it out in the clone.

## Skills

| Skill | What it does | Invocation | Cost |
|---|---|---|---|
| | No skills published yet. | | |

## Agents

| Agent | Role |
|---|---|
| `implementer` | Writes and commits one bounded unit of work. Never reviews its own work. |
| `reviewer` | Runs the `code-review` skill on a commit range. Never edits or commits. |

## Layout

```
skills/            active skills, one folder each with a SKILL.md
agents/            subagent definitions
_incubating/       work in progress, loaded by the plugin to try out
_deprecated/       retired skills, not loaded by the plugin
scripts/           repo tooling: check-skills.py, skill-usage.py
licenses/          notices of the projects pstache copies from
.claude-plugin/    plugin and marketplace manifests
assets/            logo and images
```

## Checking skill usage

```
scripts/skill-usage.py --days 14
```

Counts skill loads from Claude Code transcripts and the OpenCode database, split into model loads and slash commands, and lists pstache skills that never loaded.

## Status

Early draft. No skills are published yet.

## License

[MIT](LICENSE)
