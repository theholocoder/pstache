---
name: pr
description: "Write a pull request title and body: summary visual, before-and-after evidence with screenshots for visual changes, and merge danger. Use when opening or describing a PR, or when another skill drafts one."
metadata:
  cost: inline
  credits: "Summary views from Dex Horthy's show-me skill (humanlayer), via Matt Pocock's pr skill."
---

# Pull request

## Title

Follow the repo's commit title convention (Conventional Commits when it has none). Say what changes for the user, not how.

## Body

Skip preambles and keep prose short. Use the glossary's terms (path in `docs/agents/domain.md`, else `GLOSSARY.md`).

```markdown
## Summary

<two or three sentences: the motivation and the solution>

<one visual: diagram, diff sketch, or tree>

## Evidence

<screenshots for visual changes, then test runs or command output>

## Merge danger

**Door:** <one-way or two-way>

**Blast radius:** <one word>

<optional: what could break>

Closes #<n>
```

### Summary

Pick the smallest visual that makes the point: pseudocode, a call tree, a component tree, a file tree, a Mermaid diagram, or a `diff` sketch of the shape that changed. Examples in [references/summary-views.md](references/summary-views.md).

### Evidence

Show that the change works, before and after.

**Visual changes need screenshots.** A reviewer can't judge a UI change from a diff. Capture the change from the real app, one screenshot per page it touches, or only the component when that is all that changed (Playwright `locator(...).screenshot()`). Use the repo's `verify-*` skill when one exists, else its Playwright or Cypress setup, else a headless browser.

- Save screenshots in a directory from `mktemp -d`, never a fixed `/tmp` path, and never in the repo. A shell variable doesn't survive between Bash calls: reuse the printed path.
- Look at each one before using it: it must show the change, not a login page, a spinner, or an error.
- `gh` cannot upload images. Put a placeholder per screenshot in the body (`![settings](<drop settings.png here>)`), list the local paths to the user, and ask them to drag the files into the PR.
- If the app can't run here, don't invent a screenshot. Write what blocked it and what the reviewer should look at, and tell the user.

**Other evidence** completes screenshots, and replaces them for non-visual changes: the test that failed before and passes after (as pseudocode), command output, a `verify-*` run.

### Merge danger

- **Door.** Two-way: cheap to roll back. One-way: destructive or hard to reverse (data migrations, deleted data, published APIs).
- **Blast radius.** What the change could affect beyond the diff: consumers, layout, mobile, performance.

### Closes

One `Closes #<n>` line per task issue the PR completes, so merging closes them.

## Publish

Never push or open the PR without the user's go-ahead. With it: `gh pr create --title "..." --body-file <file>`.
