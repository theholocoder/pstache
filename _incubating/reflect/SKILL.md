---
name: reflect
description: "Mine the current conversation for durable learnings with one review subagent, then propose skill edits or new skills, applied only after approval. Use for /reflect."
disable-model-invocation: true
metadata:
  cost: 1-agent
---

# Reflect

Mine the current conversation for durable learnings, then route each into a skill edit or a new skill. Skill changes affect every future session, so nothing is applied without approval.

Skip when the conversation is trivial, or an existing skill was followed and covered everything. A one-off is not a learning. Look for corrections the user repeated, steps the agent had to rediscover, commands that worked after failing, and workflows that happened more than once.

## Write scope

Two targets only, as defined by the **create-skill** skill: the pstache checkout, and the project's `.claude/skills/`. Resolve the real path (`realpath -m <target>`) before every write and refuse anything else, in particular `~/.claude/plugins/` and other installed copies.

## 1. Locate the transcript

- Claude Code: `~/.claude/projects/<workspace path with / replaced by ->/<session-id>.jsonl`. The newest file is usually this session; confirm by matching its first user message.
- OpenCode: `opencode export <session-id>` for the session whose directory is the workspace.

Transcripts can hold secrets: copy them only to the temp directory and redact secrets from any digest. If no transcript can be read, write a digest of the conversation (requests, corrections, failures, final fixes) to the temp directory instead. Never read other workspaces' transcripts.

## 2. Spawn one reviewer

Spawn one read-only subagent with this prompt, `<TRANSCRIPT>` replaced by the path:

````markdown
Review a finished agent conversation and extract durable learnings that should change a skill.

Transcript: <TRANSCRIPT> (Claude Code JSONL or OpenCode export; also read any digest next to it).

Read it fully, then list the installed skills so findings route to real files: the pstache checkout (`skills/`, `_incubating/`), `~/.claude/skills/`, and the project's `.claude/skills/`. Look through three lenses:

1. Judgment: where the user corrected, redirected, or rejected the agent. Why did the agent err, and what rule would have prevented it?
2. Tooling: commands, flags, APIs, or paths the agent got wrong first; steps repeated by hand; anything a script, lint, or check could enforce instead of prose.
3. Divergent: workflows no skill covers; skills that should have loaded and did not; skills followed that were wrong or stale.

For each finding return:
- Evidence: a quote or message reference.
- Learning: the durable rule, one sentence, general beyond this conversation.
- Routing, exactly one of: `edit skill: <path>` with the change; `tune description: <path>`; `new skill: <name>` with purpose and trigger, and whether it belongs in pstache or the project; `structural: <lint | script | config | runtime check>`.
- Confidence: high, medium, or low, and why.

Drop one-offs, task-specific facts, and anything a skill already says. Edit nothing. Return findings ordered by confidence.
````

## 3. Verify and filter

Do not trust the reviewer blindly. Spot-check each quote against the transcript and each path against the filesystem; drop what does not exist. Drop duplicates and covered findings. Move findings a lint, script, or check would enforce better than prose to Backlog. Drop low-confidence findings unless the user asked for everything.

## 4. Present and wait

Show Accepted (target path, intended change, diff), Rejected (one-line reason), and Backlog. Wait for explicit approval of each Accepted row. Silence is not approval.

## 5. Apply

Follow the **create-skill** skill for each approved row. A one-bullet fix may be edited in place. Never commit or push. Run `scripts/check-skills.py` in the pstache checkout if a pstache skill changed.

## 6. Summarize

One line each: edits applied, skills created, backlog items with the suggested structural fix, findings dropped with the reason.
