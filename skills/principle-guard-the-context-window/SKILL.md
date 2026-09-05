---
name: principle-guard-the-context-window
description: "Use when large outputs, long files, repeated reads, or broad exploration threaten the available context, or when planning how to divide such work into bounded phases."
disable-model-invocation: true
---

# Guard the context window

The context window is finite and non-renewable within a session. Every token that enters should earn its place.

**Why:** Context overflow degrades reasoning quality, creates compression artifacts, and halts progress. Unlike compute or time, context spent inside a session cannot be reclaimed.

**Pattern:**

- **Isolate large payloads.** Route verbose outputs, screenshots, and large documents to subagents. The main context gets summaries, not raw data.
- **Read selectively.** Read only files relevant to the current task.
- **Keep frequently used content inline.** Put templates and references used on every invocation in the skill file to avoid a separate read each time.
- **Size phases and cap scope.** Limit files per phase, set turn budgets, and account for mechanism costs.
