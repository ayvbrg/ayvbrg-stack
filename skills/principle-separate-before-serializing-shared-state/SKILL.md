---
name: principle-separate-before-serializing-shared-state
description: "Use when concurrent agents, processes, or other actors may write the same files, branches, keys, or mutable objects, especially before deciding to add locks or serialize work."
disable-model-invocation: true
---

# Separate before serializing shared state

When concurrent actors might share mutable state, first ask whether they need the same mutable object. If not, eliminate the sharing. When sharing is necessary, enforce serialization through lockfiles, sequential phases, or exclusive ownership. Instructions and conventions are not concurrency control.

**Why:** Concurrent writes to shared state create race conditions that are intermittent, hard to reproduce, and expensive to debug. Telling agents or goroutines to "take turns" does not work.

**Pattern:**

1. **Identify shared mutable state** (files both read and write, branches both push to, APIs both define and consume).
2. **Default: eliminate the shared write target.** Ask: do these actors need one canonical object, or are they publishing independent facts? Give each actor its own owned file, key, branch, or state directory, and merge only at the boundary where state is read or reported. Two workers that write their own `lastX` field into one `state.json` still share mutable state. Separate `indexer-state.json` and `metrics-state.json` files eliminate that sharing.
3. **Only when one shared write target is a real invariant, serialize access structurally** (lockfiles, sequential phases, single-writer actor, or atomic compare-and-swap). Treat "we need a lock" as a design smell to check, not as the default answer.
