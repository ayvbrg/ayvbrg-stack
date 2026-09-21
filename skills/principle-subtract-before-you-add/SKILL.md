---
name: principle-subtract-before-you-add
description: "Use when an addition or rewrite can start from a simpler base."
---

# Subtract before you add

Remove unnecessary complexity before building on a system. Keep removals within the requested scope and preserve required behavior.

- Remove dead code, redundant validators, and obsolete references before introducing their replacement.
- Reach the smallest useful design before polishing it.
- Design for observed usage and stated requirements. Avoid speculative parsers, guards, and compatibility paths.
- Remove repeated instructions and unnecessary templates from prompts while preserving their operational requirements.
- Delete a reference with no distinct content after updating its callers.

[Minimize reader load](../principle-minimize-reader-load/SKILL.md) evaluates the resulting structure. This principle determines the order of the work.
