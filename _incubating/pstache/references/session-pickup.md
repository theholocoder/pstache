# Session pickup

**You own the resume point. Read the prior trail; don't redo it.** This playbook covers handoffs: it picks up the resume note that [Pause safely](pause-safely.md) writes.

1. **Find the trail**: a resume note the user names (`<slug>-resume.md` in the temp directory), a pushed branch, or this workspace's transcripts in `~/.claude/projects/<workspace path with / and . as ->/`. From a resume note, load the skills it suggests and read the artifacts it points to. Read only this workspace's folder. Read a long transcript in a read-only subagent and keep the reduced timeline.
2. **Rebuild the state**: branch and worktree, what landed (`git log`, `git diff` against the base), open tasks, decisions made. The trail is authoritative; don't re-derive it.
3. **Diff done against planned** and name the resume point. Don't rerun finished work.
4. **Switch to the matching playbook** for the rest.
5. **Verify inherited claims** on the real artifact before building on them. A prior "it passes" is not proof.

**Reply:** where the prior session stopped, what you inherited, what you redid (ideally nothing), and the resume point.
