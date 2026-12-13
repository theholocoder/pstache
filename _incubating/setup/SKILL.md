---
name: setup
description: "Configure a repo for the pstache skills: where specs and tasks live (GitHub issues or local markdown) and where the glossary and ADRs live. Use for /setup, once per repo, or when a skill finds no docs/agents/ files."
disable-model-invocation: true
metadata:
  cost: inline
---

# Setup

Write the per-repo configuration that `spec`, `tasks`, `implement`, `domain-modeling` and `grill` read:

- **Issue tracker.** Where specs and tasks live, and the commands to read and write them.
- **Domain docs.** Where the glossary and ADRs live, and how skills use them.

Explore, present what you found, confirm with the user, then write.

## 1. Explore

Read what exists. Don't assume.

- `git remote -v`: GitHub, another forge, or no remote?
- `CLAUDE.md` and `AGENTS.md` at the root: which exists, and does either already hold an `## Agent skills` section?
- `GLOSSARY.md`, `GLOSSARY-MAP.md`, `docs/adr/`, and any `src/*/docs/adr/`.
- `docs/agents/`: an earlier run of this skill.
- `.scratch/`: local-markdown tracking already in use.
- Monorepo signals: `pnpm-workspace.yaml`, a `workspaces` field in `package.json`, packages with their own `src/`.

## 2. Ask, one section at a time

Lead each section with the recommended answer so the user can accept it in a word. Skip a section when exploration settled it.

**Issue tracker.**

- **GitHub** (recommended when the remote is on GitHub): the spec is a parent issue, each task a sub-issue, blocking edges are native issue dependencies. Uses `gh`.
- **Local markdown** (recommended without a remote): files under `.scratch/<feature>/`.
- **Other**: the user describes the workflow in one paragraph; record it as written.

**Domain docs.** Default to single context: `GLOSSARY.md` and `docs/adr/` at the root, as markdown in the repo whatever the tracker is. Offer multi-context (a root `GLOSSARY-MAP.md` pointing at one `GLOSSARY.md` per context) only when exploration found monorepo signals.

## 3. Confirm

Show drafts of `docs/agents/issue-tracker.md`, `docs/agents/domain.md`, and the `## Agent skills` block. Let the user edit them.

## 4. Write

- `docs/agents/issue-tracker.md` from [assets/issue-tracker-github.md](assets/issue-tracker-github.md) or [assets/issue-tracker-local.md](assets/issue-tracker-local.md). For "other", write it from the user's description, with the same sections.
- `docs/agents/domain.md` from [assets/domain.md](assets/domain.md), adjusted for the chosen layout.
- The block below, in `CLAUDE.md` if it exists, else in `AGENTS.md`. If neither exists, ask which to create. Update an existing `## Agent skills` block in place.

```markdown
## Agent skills

- Issue tracker: <one-line summary>. See `docs/agents/issue-tracker.md`.
- Domain docs: <single or multi context>. See `docs/agents/domain.md`.
```

On GitHub, create the `spec` and `task` labels if they are missing (`gh label create`).

## 5. Report

List the files written. The user can edit `docs/agents/*.md` directly later; rerun this skill only to switch tracker.
