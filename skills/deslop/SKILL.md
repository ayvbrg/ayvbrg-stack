---
name: deslop
description: "Remove AI-written code patterns from a branch's diff. Use before committing code changes, when preparing code for review, or when the user asks to deslop."
---

# Remove AI code slop

Read the diff against the fixed point the user supplies, or the branch's merge-base when they supply none, and remove the slop the branch introduced. Prose a human reads belongs to **unslop**.

## Focus areas

- Comments that narrate what the code already says. [No comments](../no-comments/SKILL.md) and its designated exception owner decide what stays, over local style. Consulting the policy does not invoke its cleanup workflow.
- Defensive checks and try/catch blocks that are abnormal for a trusted internal path.
- Casts that exist only to silence the type checker.
- Deep nesting that an early return would flatten.
- Anything else inconsistent with the surrounding file and the wider codebase.

## Guardrails

- Keep behavior unchanged except to fix a clear bug, and say so when you do. A cleanup that changes behavior is a bug you just wrote.
- Make minimal focused edits rather than a broad rewrite, per [Laziness protocol](../principle-laziness-protocol/SKILL.md).
- Touch only lines this branch introduced. Mention pre-existing slop and leave it, so the diff stays reviewable.
- Run the repository gate after any cleanup edit. With no edits, reuse a recorded passing result only when the code, inputs, environment, and verification method are unchanged; otherwise run the gate.

**Reply:** one to three sentences: what you removed, and anything you deliberately left.
