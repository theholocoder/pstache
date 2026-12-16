# Pause safely

**You own a clean stop: leave a checkpoint a fresh agent can resume from.** Only on an explicit request to stop or to hand off to another session. "Keep going" means don't pause. This playbook covers handoffs: write the note here, and [Session pickup](session-pickup.md) picks it up.

1. **Stop at a safe boundary.** Finish or back out of the current step. Start nothing new; stop running subagents.
2. **Take no irreversible action** to pause: no push, no PR.
3. **Make the work durable.** Commit uncommitted edits as one `wip:` commit on the current branch. If the tree is broken, say so in one line of the commit body.
4. **Write the resume note** to a file in the temp directory (`$TMPDIR`, else `/tmp`: `<slug>-resume.md`), never in the workspace: goal, what you were doing, what's done and verified, current state, next steps, key files, gotchas, and the skills the next session should load. When the user says what the next session is for, tailor the note to it.
   - Reference specs, ADRs, issues, PRs, commits, and diffs by path or URL; don't copy them.
   - Redact secrets: API keys, passwords, tokens, personal data.

**Reply:** where you are, the commits you made and whether the tree is clean, the resume note's path, and the first action on resume.
