---
name: deslop
description: "Use before committing code changes, when preparing code for review, or when the user asks to remove AI-written code patterns from a branch's diff."
---

# Remove AI code slop

Read the diff against the fixed point the user supplies, or the branch's merge-base when they supply none, and remove the slop the branch introduced.

The companion to **unslop**, which owns prose a human reads. This one owns the code.

## Focus areas

- Comments that narrate what the code already says. Follow [No comments](../no-comments/SKILL.md) and its designated exception owner for what to preserve; local style does not override those exceptions. Consulting the policy does not invoke its cleanup workflow.
- Defensive checks and try/catch blocks that are abnormal for a trusted internal path.
- Casts that exist only to silence the type checker.
- Deep nesting that an early return would flatten.
- Anything else inconsistent with the surrounding file and the wider codebase.

## Guardrails

- Behavior stays unchanged unless you are fixing a clear bug. Say so when you do.
- Minimal focused edits rather than a broad rewrite, per [Laziness protocol](../principles/references/laziness-protocol.md).
- Only lines this branch introduced. Pre-existing slop gets mentioned and left, so the diff stays reviewable.
- Run the repository gate after any cleanup edit. If cleanup makes no changes, reuse a recorded passing result only when the code, inputs, environment, and verification method remain unchanged; otherwise run the gate. A cleanup that changes behavior is a bug you just wrote.

**Reply:** one to three sentences. What you removed, and anything you deliberately left.
