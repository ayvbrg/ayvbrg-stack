---
name: deslop
description: Remove AI-generated code slop from a diff before it is committed or reviewed. Use before a commit, before opening a pull request, or when a diff reads as machine-written.
---

# Remove AI code slop

Read the diff against the fixed point the user supplies, or the branch's merge-base when they supply none, and remove the slop the branch introduced.

The companion to **unslop**, which owns prose a human reads. This one owns the code.

## Focus areas

- Comments that narrate what the code already says, or that break the file's local style.
- Defensive checks and try/catch blocks that are abnormal for a trusted internal path.
- Casts that exist only to silence the type checker.
- Deep nesting that an early return would flatten.
- Anything else inconsistent with the surrounding file and the wider codebase.

## Guardrails

- Behavior stays unchanged unless you are fixing a clear bug. Say so when you do.
- Minimal focused edits rather than a broad rewrite, per **principle-laziness-protocol**.
- Only lines this branch introduced. Pre-existing slop gets mentioned and left, so the diff stays reviewable.
- Run the repository gate afterward. A cleanup that changes behavior is a bug you just wrote.

**Reply:** one to three sentences. What you removed, and anything you deliberately left.
