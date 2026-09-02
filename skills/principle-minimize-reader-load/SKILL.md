---
name: principle-minimize-reader-load
description: "Apply when code or a diff carries avoidable complexity."
disable-model-invocation: true
---

# Minimize Reader Load

Aim for the required result with the least code and coordination a maintainer must carry.

Track two costs:

1. **Layers to trace.** Indirections between a question and its answer.
2. **State to hold.** Hidden or mutable context the reader must remember.

## Method

- Delete dead code, redundant validation, stubs, and orphan references before adding anything.
- Make the smallest change that reaches the target. Revert speculative cleanup.
- Collapse one-caller wrappers, pass-through adapters, and layers that repeat an interface without hiding decisions.
- Consolidate repeated choices behind one source of truth.
- Shrink state scope. Prefer derived values and local state over synchronized copies.
- Reject speculative abstractions, validators, retries, persistence, and compatibility paths.
- Add a boundary only when it removes more branching, duplicated rules, or reader work than it creates.

The check is concrete. A new reader should quickly answer where a value comes from, what can change it, and where its invariant lives. If the diff increases that search without removing more elsewhere, simplify it.
