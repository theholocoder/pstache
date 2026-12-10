---
name: architect
description: "Sketch types, signatures, and module boundaries before writing code, then keep the implementation to that shape. Use for \"architect this\", \"design this\", \"how should we structure X\", or non-trivial work where jumping to code would lock in the wrong shape."
metadata:
  cost: inline
---

# Architect

Before writing code:

1. Trace every system the change touches: callers, data stores, state owners, tests.
2. Sketch two different shapes for it: types, signatures, module boundaries. Use the **codebase-design** vocabulary.
3. Pick the shape where each piece of state has one owner, each task has one way to do it, and callers need to know least. Show both sketches and the reason for the pick.
4. Keep the implementation to that shape. If workarounds start to repeat, stop and redesign instead of patching.

For a large or contested design, follow the codebase-design skill's design-it-twice process with parallel sketches instead of sketching alone.
