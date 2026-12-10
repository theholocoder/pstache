---
name: git-guardrails
description: "Install a Claude Code PreToolUse hook that blocks dangerous git commands (push, reset --hard, clean -f, branch -D, checkout ., restore .). Use for /git-guardrails."
disable-model-invocation: true
metadata:
  cost: inline
---

# Git guardrails

Install a PreToolUse hook that blocks dangerous git commands before they run. When a command is blocked, the agent sees a message that the user has not given it authority for that command.

Blocked by default: `git push` (all variants), `git reset --hard`, `git clean -f`, `git clean -fd`, `git branch -D`, `git checkout .`, `git restore .`.

## Steps

1. **Ask the scope:** this project only (`.claude/settings.json`) or all projects (`~/.claude/settings.json`).
2. **Copy the hook** [scripts/block-dangerous-git.sh](scripts/block-dangerous-git.sh) to `.claude/hooks/` (project) or `~/.claude/hooks/` (global), and `chmod +x` it. It needs `jq`.
3. **Add the hook to the settings file.** Merge into the existing `hooks.PreToolUse` array; do not overwrite other settings.

   ```json
   {
     "hooks": {
       "PreToolUse": [
         {
           "matcher": "Bash",
           "hooks": [
             { "type": "command", "command": "\"$CLAUDE_PROJECT_DIR\"/.claude/hooks/block-dangerous-git.sh" }
           ]
         }
       ]
     }
   }
   ```

   For global scope, the command is `~/.claude/hooks/block-dangerous-git.sh`.
4. **Ask about the pattern list.** Add or remove patterns in the copied script if the user wants (for example, allow `git push` without `--force`).
5. **Verify:**

   ```bash
   echo '{"tool_input":{"command":"git push origin main"}}' | <path-to-script>; echo "exit $?"
   ```

   Expect exit code 2 and a `BLOCKED` line on stderr.
