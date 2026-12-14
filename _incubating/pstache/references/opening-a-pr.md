# Opening a PR

Run at the end of every playbook that changes code. Pushing and opening a PR change shared state: do them only with the user's go-ahead. Otherwise prepare the branch, commits, and text, and report what's left.

A `/implement` run is the user's go-ahead: it pushes and opens the PR without asking. Every other playbook asks first.

- **Branch.** Work on a branch or worktree off the default branch, never on it.
- **Commits.** Commit often, then rebase into small, ordered commits that each land on their own and tell the story. Amend when a fix belongs to the commit just made.
- **Title.** The repo's convention, else Conventional Commits `type(scope): subject`: imperative, short, no trailing period, naming a real symbol when one carries the change.
- **Body.** Use the `pr` skill, including screenshots for visual changes. Write it and the commit messages with `technical-writing`, then `unslop`.
- **Open.** `gh pr create --title "..." --body-file <file>`, ready for review unless the user asked for a draft. Read it back with `gh pr view` before reporting its state.
