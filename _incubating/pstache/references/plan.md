# Plan

**You own the shared understanding. The output is a spec with tasks, not code.** Used when the user asks to plan a feature, and by [Feature](feature.md) when the work is too big.

1. **Interview.** Load `grilling` and `domain-modeling`, and run the grilling session with domain-modeling throughout: challenge terms against the glossary, sharpen fuzzy words, and write each resolved term and each hard-to-reverse decision the moment it settles. Skip the interview when the conversation already settled the decisions.
2. **Spec.** When the frontier is empty and the user confirms the shared understanding, write and publish the spec with `spec`.
3. **Tasks.** Break the spec into tasks with `tasks`.
4. **Stop.** Offer `/pstache <spec>` to build it. When Feature sent you here, switch to [Spec](spec.md) instead.

**Reply:** the spec's link or path, the tasks with their blocking edges, the glossary terms and ADRs written, and `/pstache <spec>`.
