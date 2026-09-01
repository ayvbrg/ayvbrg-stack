---
name: principle-make-operations-idempotent
description: "Apply when designing commands, lifecycle steps, or processing loops that run amid crashes, restarts, and retries. Converge to the same end state regardless of partial prior runs."
disable-model-invocation: true
---

# Make Operations Idempotent

Design operations so they converge to the correct state regardless of how many times they run or where they start from. Every state-mutating operation should answer: "What happens if this runs twice? What happens if the previous run crashed halfway?"

**Why:** Commands, lifecycle operations, and processing loops run where crashes, restarts, and retries are normal. If partial state changes the next run's outcome, every restart becomes a debugging session.

**The pattern:**
- Convergent startup: scan for existing state, clean stale artifacts, adopt live sessions
- Content-based cleanup: compare by content equivalence, not creation order
- Self-healing locks: use PID-based stale lock detection
- Idempotent scheduling: failed work respawns cleanly, fresh input regenerated after each cycle

Before choosing an update or conflict policy, assign every field an owner:
bootstrap, operator, live process, or another versioned workflow. Replay may
reconcile fields owned by the operation. Replay preserves every other field.

**The test:**
1. Run the operation once, then run it again without changing state.
2. Simulate a crash at every mutation point, then rerun.
3. For a seed, migration, or upsert, change every operator- or workflow-owned
   field after the first run, then replay the operation.
4. Assert that operation-owned state converges and externally owned fields keep
   their changed values.

If any answer is "it depends on what state was left behind," the operation needs a reconciliation step.
