---
name: principle-foundational-thinking
description: "Use when sequencing shared types or verification infrastructure before dependent features, or deciding whether an increment establishes a coherent abstraction."
disable-model-invocation: true
---

# Foundational thinking

Structural decisions preserve future options. Code-level decisions protect simplicity. Over-engineering often commits to a design too early. The right foundational data structure keeps options open.

Choose the data model through [Type system discipline](../principle-type-system-discipline/SKILL.md) before sequencing its dependent work.

For concurrent ownership, apply [Separate before serializing shared state](../principle-separate-before-serializing-shared-state/SKILL.md).

**Scaffold first.** If something helps every later phase, do it first. Ask "does every subsequent phase benefit from this existing?" CI, linting, test infrastructure, and shared types are scaffold. Preserve future options through sequence. Set up infrastructure before features, and add tests before fixes. Test behavior and edge cases, not line counts. For direct verification and small, single-purpose commits, apply [Prove it works](../principle-prove-it-works/SKILL.md).

Each increment should land a coherent abstraction or deepen one that exists. Do not spread a new capability across callers as special-case coordination.

Before scaffolding, apply [Minimize reader load](../principle-minimize-reader-load/SKILL.md) to remove dead weight.
