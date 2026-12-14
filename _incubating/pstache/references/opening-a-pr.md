# Opening a PR

Run at the end of every playbook that changes code. A `/pstache` run is the user's go-ahead to push the branch and open a PR ready for review: do both without asking. Skip this playbook when [Review](review.md) stopped on must-fix findings.

- **Branch.** Never commit on the default branch. When the session is on it, create `<type>/<n>-<slug>` before the first commit: `type` is `fix` for Bug fix, `feat` for Feature and Spec, `refactor` for Refactoring, else the Conventional Commits type of the work; `n` is the issue number; `slug` is a few words of its title in kebab case. Without an issue: `<type>/<slug>`. On any other branch, stay there.
- **Commits.** Commit often, then rebase into small, ordered commits that each land on their own and tell the story. Amend when a fix belongs to the commit just made.
- **Title.** The repo's convention, else Conventional Commits `type(scope): subject`: imperative, short, no trailing period, naming a real symbol when one carries the change.
- **Body.** Use the `pr` skill, from the issue or spec, `git log $BASE..HEAD`, and `git diff --stat $BASE..HEAD`. Write it and the commit messages with `technical-writing`, then `unslop`. Add one `Closes #<n>` line per issue the PR completes: the issue, or each task issue in Spec. The body holds only what the `pr` skill produces: no review section, no verdict, no declined list, no open questions. Save it in a directory from `mktemp -d`.
- **Screenshots.** Placeholders in the body, as the `pr` skill describes. Keep their local paths for the reply.
- **Open.** `git push -u origin HEAD`, then `gh pr create --title "..." --body-file <file>`, ready for review unless the user asked for a draft. Read it back with `gh pr view --json url,title,isDraft,state` and check that it matches what you sent before reporting its state.
